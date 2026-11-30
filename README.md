# udplisten

A tiny CLI tool that listens for UDP broadcast messages and prints them to
stdout. Useful for debugging UDP-based service discovery (e.g. devices or
services that announce themselves on the local network).

## Installation

```bash
pip install udplisten
```

## Usage

```bash
udplisten --port 1234
```

`--port` is optional and defaults to `1239`.

Every received datagram is printed together with the sender address:

```text
Listening for UDP broadcasts on port 1234...
Received:
b'hello from the network'
from ('192.168.1.42', 53512)
==============
```

## Test broadcast

From another machine on the same network:

```bash
echo -n "hello" | socat - UDP-DATAGRAM:255.255.255.255:1234,broadcast
```

or with Python:

```bash
python -c "import socket; s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1); s.sendto(b'hello', ('255.255.255.255', 1234))"
```

## Releasing

This repository uses GitHub Actions to build and publish to PyPI via
[Trusted Publishing](https://docs.pypi.org/trusted-publishers/).

1. Configure a Trusted Publisher for this project on PyPI
   (PyPI project settings -> Publishing, owner `tglaubach`, repository
   `udplisten`, workflow `release.yml`).
2. Create a GitHub release with a tag like `v0.1.0` (or run the
   *Release* workflow manually with `workflow_dispatch`).

The workflow builds sdist and wheel and uploads them to PyPI.

## License

MIT
