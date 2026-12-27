# Container Security Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review an image and a Compose file by risk and order the fixes

## Prerequisites

[Updating Pinned Images](../updating-images/README.md), and the terminal in the main folder of the repository.

## Concepts

A review that lists twenty defects without an order does not help: the author repairs the easy ones first. Order them by risk, with two questions. **Who can reach it?** Anyone on the network, a person of the team, or only somebody who already entered the container. **What do they gain?** The machine, private data, one service, or nothing by itself.

| Priority | Examples |
|---|---|
| 1. Gives the machine | Socket of the engine in a container, privileged mode, engine on a network port |
| 2. Exposes data now | Port open to the network, secret in the image or in a variable |
| 3. Makes another flaw worse | Root, capabilities, files that accept writing |
| 4. Creates risk with time | No digest, no plan to update |

Then look for chains. Two small defects together can be worse than a big one, and breaking one link can stop the whole attack.

## Examples

`practice/m07/security-review/start` has a small service with notes about suppliers. Do not start its Compose file: it would open the port to your network. Collect the evidence without a published port:

```bash
docker build --tag notes-review:1 practice/m07/security-review/start
docker run --rm --cap-drop ALL notes-review:1 id
docker run --rm --cap-drop ALL notes-review:1 ls
docker run --rm --cap-drop ALL notes-review:1 grep ADMIN_TOKEN compose.yaml
```

## Expected results

```text
uid=0(root) gid=0(root) groups=0(root)
Dockerfile
compose.yaml
service.py
      ADMIN_TOKEN: not-a-real-token-notes-7
```

The service runs as root, and the token is inside the image: somebody typed it in `compose.yaml`, and `COPY . .` took that file along. Neither file looks so bad alone. Together, whoever receives the image receives the token.

## Common errors

Ordering by how easy the repair is, or by the order of the lines in the file. Treating the list of a checker as the whole review: it knows rules, not your data. Writing "insecure" without saying who can do what. Removing a leaked token from the file and continuing to use it: it is already known.

## Safety

Review only projects that are yours or that you were asked to review, and collect evidence with fictional data. When you find a real secret, do not paste it in the review: say where it is, and tell the owner to replace it.

## Guided activity

Read the three files of the folder: `compose.yaml`, `Dockerfile` and `service.py`. Without the checker, write each finding with who can reach it, what they gain and the repair. There are eight. Look for a chain that gives the token to a person on the same network. Then see what the checker finds:

```bash
python practice/check.py m07/security-review
```

```text
Checking practice/m07/security-review/start/compose.yaml
problem: api: port published beyond this machine
problem: api: writable root filesystem
problem: api: privilege escalation allowed
problem: api: no secret admin_token
problem: api: remove the variable ADMIN_TOKEN
Result: 5 problem(s).
```

Before you repair anything, test the chain without a published port. What does it print, and why?

```bash
docker run --detach --name notes-debug --cap-drop ALL --env ADMIN_TOKEN=not-a-real-token-notes-7 notes-review:1
docker exec notes-debug python -c "import urllib.request as u; print('not-a-real-token' in u.urlopen('http://127.0.0.1:8080/debug').read().decode())"
docker rm --force notes-debug
docker image rm notes-review:1
```

The checker reads only the Compose file. Put your findings in order and repair the three files. `service.py` already accepts `ADMIN_TOKEN_FILE`; put a new fictional token in `admin_token.txt`, next to `compose.yaml`, and give it to the service as a Compose secret. With `--run`, the checker also tests the user, the files of the image and one address of the service. Compare with the [answer](../answers/README.md#container-security-review).

## Summary

Order the findings by who can reach them and what they gain, and look for chains between files. Close what is exposed now, replace what leaked, and then reduce what a future flaw could do. A checker helps, and the judgment is yours.

## Navigation

[Guide](../../../README.md) · [Previous: Updating Pinned Images](../updating-images/README.md)
