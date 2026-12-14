'ro={{.HostConfig.ReadonlyRootfs}} opt={{.HostConfig.SecurityOpt}}'
ro=true opt=[no-new-privileges:true]
drop=[ALL] add=[CAP_CHOWN CAP_NET_BIND_SERVICE CAP_SETGID CAP_SETUID]
Error response from daemon: container 299ce73fa908fb3fdad982d5840aa72a980125018f00d7873db954c077e447d9 is not running

read_only: true: an attacker who gets into the container can't change the site, the config or the binaries, or leave tools behind. This is the line that stopped touch.
tmpfs: nginx gets the two folders it needs to write to (cache and PID file). They live only in memory and are wiped whenever the container restarts.
no-new-privileges: a process inside can't gain root through a setuid program.
cap_drop: ALL: root inside the container loses its special powers, like changing the network, mounting things or reading other users' files.
cap_add: only four powers come back. NET_BIND_SERVICE lets nginx use port 80, SETUID/SETGID let it switch to the nginx user, and CHOWN lets it set ownership on its cache folders.
