import copy
import unittest

from scripts.compose_contract import contract_errors, stack_errors

VALID = {
    "services": {"api": {
        "ports": [{"host_ip": "127.0.0.1", "target": 8080, "published": "8080"}],
        "read_only": True, "cap_drop": ["ALL"],
        "security_opt": ["no-new-privileges:true"],
        "volumes": [{"type": "volume", "source": "data", "target": "/data"}],
    }},
    "volumes": {"data": {}},
}


class ComposeContractTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(contract_errors(VALID), [])

    def test_each_defect_is_reported(self):
        defects = {
            "port published beyond this machine": {"ports": [{"target": 8080, "published": "8080"}]},
            "privileged container": {"privileged": True},
            "writable root filesystem": {"read_only": False},
            "Linux capabilities not dropped": {"cap_add": ["NET_ADMIN"]},
            "privilege escalation allowed": {"security_opt": []},
            "only named volumes are allowed": {"volumes": [{"type": "bind", "source": "/"}]},
            "host network": {"network_mode": "host"},
        }
        for message, change in defects.items():
            with self.subTest(message=message):
                config = copy.deepcopy(VALID)
                config["services"]["api"].update(change)
                self.assertEqual(contract_errors(config), ["api: " + message])

    def test_inventory(self):
        config = copy.deepcopy(VALID)
        config["services"]["extra"] = config["services"]["api"]
        config["volumes"] = {}
        self.assertEqual(contract_errors(config),
                         ["unexpected services: api, extra", "missing data volume"])


class StackContractTests(unittest.TestCase):
    def config(self):
        service = copy.deepcopy(VALID["services"]["api"])
        inner = dict(copy.deepcopy(service), ports=[], networks={"back": None})
        return {"services": {"api": service, "db": dict(inner, environment={"POSTGRES_PASSWORD_FILE": "/x"}),
                             "migrate": inner},
                "networks": {"back": {"internal": True}}, "volumes": {"data": {}}}

    def test_valid(self):
        self.assertEqual(stack_errors(self.config()), [])

    def test_each_defect_is_reported(self):
        config = self.config()
        config["services"]["migrate"]["ports"] = VALID["services"]["api"]["ports"]
        config["services"]["db"]["environment"] = {"POSTGRES_PASSWORD": "x"}
        config["networks"]["back"]["internal"] = False
        self.assertEqual(stack_errors(config), [
            "migrate: port published", "db: reachable beyond the internal network", "db: password in a variable"])


if __name__ == "__main__":
    unittest.main()
