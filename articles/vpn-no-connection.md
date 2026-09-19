# VPN will not connect, or connects with no access

## Symptoms

The client errors, or shows connected while internal sites fail.

## Steps

1. Confirm the internet works without the VPN.
2. If sign-in fails, check for a locked account, an expired password or a missing VPN group.
3. If it connects but names fail, compare `nslookup intranet` with a connection to a known internal IP. If the IP works, it is DNS.
4. If neither works, run `route print` and look for the internal network range.
5. If it fails on one network only, try a phone hotspot. Some guest networks block VPN traffic.
6. Check for an overlap. A home network using the same range as the office can break routing.

## Confirm the fix

The user opens an internal site by name.

## Escalate when

Escalate to networking if several users are affected, or if the route is missing after a reconnect. Include the client version and exact error.
