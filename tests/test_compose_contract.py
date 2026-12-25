import copy
import unittest

from scripts.compose_contract import contract_errors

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


if __name__ == "__main__":
    unittest.main()
