# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.90.2](https://github.com/dryvist/ansible-proxmox/compare/v2.90.1...v2.90.2) (2026-12-29)


### Bug Fixes

* **sanoid:** keep the longer retention of two datasets on one node ([#1694](https://github.com/dryvist/ansible-proxmox/issues/1694)) ([eaac55c](https://github.com/dryvist/ansible-proxmox/commit/eaac55c862d3138440e7166cf62c3232d28c1954))

## [2.90.1](https://github.com/dryvist/ansible-proxmox/compare/v2.90.0...v2.90.1) (2026-12-28)


### Bug Fixes

* **syncoid:** keep the Splunk and Langfuse data out of replication ([#1702](https://github.com/dryvist/ansible-proxmox/issues/1702)) ([5208a52](https://github.com/dryvist/ansible-proxmox/commit/5208a5263d3f1ca41592f6371d6fcb456b1b93a5))

## [2.90.0](https://github.com/dryvist/ansible-proxmox/compare/v2.89.1...v2.90.0) (2026-12-28)


### Features

* **syncoid:** replicate the Splunk index disks and the Langfuse data ([#1698](https://github.com/dryvist/ansible-proxmox/issues/1698)) ([bbbcdc3](https://github.com/dryvist/ansible-proxmox/commit/bbbcdc30aad189d955a38890283abd8c6ea00d09))


### Bug Fixes

* **load_tofu:** accept an app inventory without storage datasets ([#1700](https://github.com/dryvist/ansible-proxmox/issues/1700)) ([ca279f3](https://github.com/dryvist/ansible-proxmox/commit/ca279f3fd030ed6b9bd71840a6e07e42fcf22951))

## [2.89.1](https://github.com/dryvist/ansible-proxmox/compare/v2.89.0...v2.89.1) (2026-12-27)


### Performance

* **ci:** reuse verified checks on identical content ([#1691](https://github.com/dryvist/ansible-proxmox/issues/1691)) ([7d06127](https://github.com/dryvist/ansible-proxmox/commit/7d061270a68492a7501f1205bf223513fef111a7))

## [2.89.0](https://github.com/dryvist/ansible-proxmox/compare/v2.88.1...v2.89.0) (2026-12-26)


### Features

* **nix:** take the release from the shared pins ([#1688](https://github.com/dryvist/ansible-proxmox/issues/1688)) ([89cf1b0](https://github.com/dryvist/ansible-proxmox/commit/89cf1b0795faae50e83ba776c3095e0070da17b6))

## [2.88.1](https://github.com/dryvist/ansible-proxmox/compare/v2.88.0...v2.88.1) (2026-12-26)


### Bug Fixes

* **pve_backup_jobs:** let a tags job omit the node ([#1684](https://github.com/dryvist/ansible-proxmox/issues/1684)) ([c57144a](https://github.com/dryvist/ansible-proxmox/commit/c57144a421a4c531e78423f44bdeba1f05e4a33d))


### Performance

* **ssh_ca_trust:** ask each container only once ([#1685](https://github.com/dryvist/ansible-proxmox/issues/1685)) ([8132975](https://github.com/dryvist/ansible-proxmox/commit/813297521115b0a2e9e28160002a5f73093552a4))

## [2.88.0](https://github.com/dryvist/ansible-proxmox/compare/v2.87.4...v2.88.0) (2026-12-26)


### Features

* **pve_backup_jobs:** back up the guests that hold their own data ([#1681](https://github.com/dryvist/ansible-proxmox/issues/1681)) ([dcfe6fb](https://github.com/dryvist/ansible-proxmox/commit/dcfe6fb9f8ed710562bd2051d1a7b447fc347382))

## [2.87.4](https://github.com/dryvist/ansible-proxmox/compare/v2.87.3...v2.87.4) (2026-12-26)


### Bug Fixes

* **backup:** add openbao-30 to the job that follows its guests ([#1678](https://github.com/dryvist/ansible-proxmox/issues/1678)) ([e360728](https://github.com/dryvist/ansible-proxmox/commit/e360728a6a0958c1755651549c37018401f53df5))

## [2.87.3](https://github.com/dryvist/ansible-proxmox/compare/v2.87.2...v2.87.3) (2026-12-26)


### Bug Fixes

* **backup:** name a guest by its inventory key in the backup jobs ([#1675](https://github.com/dryvist/ansible-proxmox/issues/1675)) ([9c75dcb](https://github.com/dryvist/ansible-proxmox/commit/9c75dcb7356985b6f3924eb402ac633305a1a558))

## [2.87.2](https://github.com/dryvist/ansible-proxmox/compare/v2.87.1...v2.87.2) (2026-12-26)


### Bug Fixes

* **backup:** let a names job follow its guests across nodes ([#1672](https://github.com/dryvist/ansible-proxmox/issues/1672)) ([2187b27](https://github.com/dryvist/ansible-proxmox/commit/2187b2711d8a9eaf41fbf02226a1dea174647195))

## [2.87.1](https://github.com/dryvist/ansible-proxmox/compare/v2.87.0...v2.87.1) (2026-12-24)


### Bug Fixes

* **inventory:** start the stop-mode backup job after the node job ([#1668](https://github.com/dryvist/ansible-proxmox/issues/1668)) ([544a424](https://github.com/dryvist/ansible-proxmox/commit/544a424160e060ecd819d81b01d61b384e08f7ac))
* **sanoid:** keep no snapshots of the atop dataset ([#1666](https://github.com/dryvist/ansible-proxmox/issues/1666)) ([cc00171](https://github.com/dryvist/ansible-proxmox/commit/cc00171d67fa66f68aa06f3d242ff3f7acad9ab1))
* **syncoid:** pull only datasets of guests on the source node ([#1667](https://github.com/dryvist/ansible-proxmox/issues/1667)) ([3b80e34](https://github.com/dryvist/ansible-proxmox/commit/3b80e342ca3424164655dc170fe6830b5b3a10ef))

## [2.87.0](https://github.com/dryvist/ansible-proxmox/compare/v2.86.0...v2.87.0) (2026-12-24)


### Features

* **sanoid:** shorten snapshot retention of high-churn guests ([#1663](https://github.com/dryvist/ansible-proxmox/issues/1663)) ([80ef7b7](https://github.com/dryvist/ansible-proxmox/commit/80ef7b7f68e91578a2a2f59899a7e59869755146))

## [2.86.0](https://github.com/dryvist/ansible-proxmox/compare/v2.85.0...v2.86.0) (2026-12-24)


### Features

* **ci:** call the shared agent workflows at v4 ([#1660](https://github.com/dryvist/ansible-proxmox/issues/1660)) ([323b903](https://github.com/dryvist/ansible-proxmox/commit/323b90356cfff8b74f8cee0f62df83a2a0fd9aa6))

## [2.85.0](https://github.com/dryvist/ansible-proxmox/compare/v2.84.0...v2.85.0) (2026-12-24)


### Features

* **ci:** remove the unused agent jobs ([#1657](https://github.com/dryvist/ansible-proxmox/issues/1657)) ([f5e0e86](https://github.com/dryvist/ansible-proxmox/commit/f5e0e86b885ea76d801c353b11c1ef4d6eaeeb7c))

## [2.84.0](https://github.com/dryvist/ansible-proxmox/compare/v2.83.2...v2.84.0) (2026-12-23)


### Features

* **ssh_ca_trust:** offer only the strongest ciphers and MACs ([#1654](https://github.com/dryvist/ansible-proxmox/issues/1654)) ([9b8d1e9](https://github.com/dryvist/ansible-proxmox/commit/9b8d1e957e861d35609eceae56a2a05123a8da45))

## [2.83.2](https://github.com/dryvist/ansible-proxmox/compare/v2.83.1...v2.83.2) (2026-12-23)


### Bug Fixes

* compare text by real lines in ssh_ca_trust and pve_ha ([#1651](https://github.com/dryvist/ansible-proxmox/issues/1651)) ([9546379](https://github.com/dryvist/ansible-proxmox/commit/954637917c7f56768a5598aee6ea5bba05a84cac))

## [2.83.1](https://github.com/dryvist/ansible-proxmox/compare/v2.83.0...v2.83.1) (2026-12-23)


### Bug Fixes

* **ssh_ca_trust:** replace a host certificate that cannot be read ([#1648](https://github.com/dryvist/ansible-proxmox/issues/1648)) ([20afee3](https://github.com/dryvist/ansible-proxmox/commit/20afee329f266683704fcfd720798bbc3e6a5262))

## [2.83.0](https://github.com/dryvist/ansible-proxmox/compare/v2.82.0...v2.83.0) (2026-12-23)


### Features

* **ssh_ca_trust:** use key and certificate sign-in only on nodes ([#1645](https://github.com/dryvist/ansible-proxmox/issues/1645)) ([832b306](https://github.com/dryvist/ansible-proxmox/commit/832b3066a2eb9f4e7e51c9467e537e6d7a90e122))

## [2.82.0](https://github.com/dryvist/ansible-proxmox/compare/v2.81.2...v2.82.0) (2026-12-23)


### Features

* **pve_backup_jobs:** back up every guest that needs it, every night ([#1638](https://github.com/dryvist/ansible-proxmox/issues/1638)) ([8af1d1f](https://github.com/dryvist/ansible-proxmox/commit/8af1d1f4bd5e45e16edbcb1af52d46f24876fb81))


### Bug Fixes

* **crash_diagnostics:** apply only the role's own kernel settings ([#1639](https://github.com/dryvist/ansible-proxmox/issues/1639)) ([5e341c5](https://github.com/dryvist/ansible-proxmox/commit/5e341c5b7c60ed0887853c4965e37117e130a0d7))
* **crash_diagnostics:** remove temporary mount points with rmdir ([#1637](https://github.com/dryvist/ansible-proxmox/issues/1637)) ([9419739](https://github.com/dryvist/ansible-proxmox/commit/9419739cfd3aca092a911c3039e6a6af021c5b65))
* **inventory:** start no stop-mode backup on the day of the guest updates ([#1641](https://github.com/dryvist/ansible-proxmox/issues/1641)) ([e4ba913](https://github.com/dryvist/ansible-proxmox/commit/e4ba913aeabdd020fc35b53a501be8397b6ef5fd))
* **kernel_tuning:** keep the bridge filter on when sysctl files load ([#1640](https://github.com/dryvist/ansible-proxmox/issues/1640)) ([7e1094c](https://github.com/dryvist/ansible-proxmox/commit/7e1094cad44e536a4d76cbf3e2e8d4ffd742fe71))
* **pve_backup_jobs:** set the backup flag on protected containers ([#1642](https://github.com/dryvist/ansible-proxmox/issues/1642)) ([874cf94](https://github.com/dryvist/ansible-proxmox/commit/874cf94d31653eef03b1cac21e80d0b6ab270e63))

## [2.81.2](https://github.com/dryvist/ansible-proxmox/compare/v2.81.1...v2.81.2) (2026-12-23)


### Bug Fixes

* **nvidia_driver:** follow the running kernel and leave the guest's power limit alone ([#1634](https://github.com/dryvist/ansible-proxmox/issues/1634)) ([fc17fc5](https://github.com/dryvist/ansible-proxmox/commit/fc17fc55c3fa5cdb6bb841b00bbfae5849141882))

## [2.81.1](https://github.com/dryvist/ansible-proxmox/compare/v2.81.0...v2.81.1) (2026-12-23)


### Bug Fixes

* **crash_diagnostics:** use default boot ordering for the memory logger ([#1630](https://github.com/dryvist/ansible-proxmox/issues/1630)) ([6847c09](https://github.com/dryvist/ansible-proxmox/commit/6847c095cafab1fb4b5afe860a396abdfed79ba7))
* **inventory:** one hung-task limit for all nodes, scrub window for one pool ([#1629](https://github.com/dryvist/ansible-proxmox/issues/1629)) ([3d3261c](https://github.com/dryvist/ansible-proxmox/commit/3d3261c6fff4d60675861bf3b9d5a22311dcd8c9))

## [2.81.0](https://github.com/dryvist/ansible-proxmox/compare/v2.80.1...v2.81.0) (2026-12-23)


### Features

* **playbooks:** leave package sources and the GPU driver to upgrades ([#1621](https://github.com/dryvist/ansible-proxmox/issues/1621)) ([84b60c7](https://github.com/dryvist/ansible-proxmox/commit/84b60c7324ae1c8e12b3291740eefc7607d21681))

## [2.80.1](https://github.com/dryvist/ansible-proxmox/compare/v2.80.0...v2.80.1) (2026-12-23)


### Bug Fixes

* **pve_backup_jobs:** start the stop-mode job before the node job ([#1622](https://github.com/dryvist/ansible-proxmox/issues/1622)) ([691d458](https://github.com/dryvist/ansible-proxmox/commit/691d458cbb51b4d2dabf6a3e9e3451f5f440f1f8))
* **pve_notifications:** send the title separator as an encoded word ([#1623](https://github.com/dryvist/ansible-proxmox/issues/1623)) ([078075f](https://github.com/dryvist/ansible-proxmox/commit/078075f127fa72747e08aacc6bf6d23bcdfc3531))

## [2.80.0](https://github.com/dryvist/ansible-proxmox/compare/v2.79.2...v2.80.0) (2026-12-22)


### Features

* **pve_backup_jobs:** add five application data disks to the guest backup ([#1617](https://github.com/dryvist/ansible-proxmox/issues/1617)) ([2893b3a](https://github.com/dryvist/ansible-proxmox/commit/2893b3a9861df02cba6a0c0eaeaa3e0f157a70e2))

## [2.79.2](https://github.com/dryvist/ansible-proxmox/compare/v2.79.1...v2.79.2) (2026-12-22)


### Bug Fixes

* **syncoid:** keep replica pulls clear of other work on the backup pool ([#1614](https://github.com/dryvist/ansible-proxmox/issues/1614)) ([997c140](https://github.com/dryvist/ansible-proxmox/commit/997c1401dd4f472f3e1f29860e3f6677c782c21b))

## [2.79.1](https://github.com/dryvist/ansible-proxmox/compare/v2.79.0...v2.79.1) (2026-12-22)


### Bug Fixes

* **pve_node_exporter:** take download hashes from the release checksum file ([#1611](https://github.com/dryvist/ansible-proxmox/issues/1611)) ([bb55a9b](https://github.com/dryvist/ansible-proxmox/commit/bb55a9b189b16278063a0050bb7f5353c995c7b7))

## [2.79.0](https://github.com/dryvist/ansible-proxmox/compare/v2.78.1...v2.79.0) (2026-12-22)


### Features

* **syncoid:** pull appdata on the backup node ([#1608](https://github.com/dryvist/ansible-proxmox/issues/1608)) ([d2f62b5](https://github.com/dryvist/ansible-proxmox/commit/d2f62b5f1381eff8371f5f2db5050c73e113abfa))

## [2.78.1](https://github.com/dryvist/ansible-proxmox/compare/v2.78.0...v2.78.1) (2026-12-22)


### Bug Fixes

* **zfs_pools:** size one node's guest pool and keep scratch out of snapshots ([#1604](https://github.com/dryvist/ansible-proxmox/issues/1604)) ([8a6320a](https://github.com/dryvist/ansible-proxmox/commit/8a6320a7faf3b605c7182263af43d14eea562968))

## [2.78.0](https://github.com/dryvist/ansible-proxmox/compare/v2.77.1...v2.78.0) (2026-12-22)


### Features

* **llm-model-store:** keep only the models a guest declares ([#1601](https://github.com/dryvist/ansible-proxmox/issues/1601)) ([05edae2](https://github.com/dryvist/ansible-proxmox/commit/05edae24fa1c18a18958fe2d8ac1be98c3576a2e))

## [2.77.1](https://github.com/dryvist/ansible-proxmox/compare/v2.77.0...v2.77.1) (2026-12-22)


### Bug Fixes

* **sanoid:** keep the scratch template on guest disks that opt out ([#1598](https://github.com/dryvist/ansible-proxmox/issues/1598)) ([3d98a03](https://github.com/dryvist/ansible-proxmox/commit/3d98a0317ecb778e53614922a872161a520a11c4))

## [2.77.0](https://github.com/dryvist/ansible-proxmox/compare/v2.76.1...v2.77.0) (2026-12-22)


### Features

* **zfs_pools:** raise the guest data quota on one node to 1280G ([#1595](https://github.com/dryvist/ansible-proxmox/issues/1595)) ([a473fae](https://github.com/dryvist/ansible-proxmox/commit/a473faefd70afe820ba8c461076944c553648df8))

## [2.76.1](https://github.com/dryvist/ansible-proxmox/compare/v2.76.0...v2.76.1) (2026-12-19)


### Bug Fixes

* **load_tofu:** check app dataset Syncoid coverage from each node's own jobs ([#1587](https://github.com/dryvist/ansible-proxmox/issues/1587)) ([f710357](https://github.com/dryvist/ansible-proxmox/commit/f710357bd56958d7127f2cf9c751d7cfe62bb872))

## [2.76.0](https://github.com/dryvist/ansible-proxmox/compare/v2.75.0...v2.76.0) (2026-12-19)


### Features

* **docker_lxc_features:** apply Docker features to app inventory guests ([#1584](https://github.com/dryvist/ansible-proxmox/issues/1584)) ([163f8f9](https://github.com/dryvist/ansible-proxmox/commit/163f8f9697dd013c30492704a00b4aa9202bb267))

## [2.75.0](https://github.com/dryvist/ansible-proxmox/compare/v2.74.2...v2.75.0) (2026-12-19)


### Features

* **docker_lxc_features:** apply Docker features to app inventory guests ([#1580](https://github.com/dryvist/ansible-proxmox/issues/1580)) ([fe1540b](https://github.com/dryvist/ansible-proxmox/commit/fe1540b0896d99787abacf4dda359ba5fcd826e1))

## [2.74.2](https://github.com/dryvist/ansible-proxmox/compare/v2.74.1...v2.74.2) (2026-12-19)


### Bug Fixes

* **jinja:** write regex escapes and backreferences with one backslash ([#1577](https://github.com/dryvist/ansible-proxmox/issues/1577)) ([e195619](https://github.com/dryvist/ansible-proxmox/commit/e1956192d2bb524842619039b2ff26b8971bb421))

## [2.74.1](https://github.com/dryvist/ansible-proxmox/compare/v2.74.0...v2.74.1) (2026-12-19)


### Bug Fixes

* **inventory:** take the app-inventory bucket from the object URI host ([#1574](https://github.com/dryvist/ansible-proxmox/issues/1574)) ([4d23780](https://github.com/dryvist/ansible-proxmox/commit/4d23780a61bb36d016601895bfd406f64c49a1d4))

## [2.74.0](https://github.com/dryvist/ansible-proxmox/compare/v2.73.0...v2.74.0) (2026-12-19)


### Features

* **zfs:** create app datasets declared in apps inventories ([#1570](https://github.com/dryvist/ansible-proxmox/issues/1570)) ([0eb9c55](https://github.com/dryvist/ansible-proxmox/commit/0eb9c55e9abb9f505a107cf4cbd305b773afd4e7))

## [2.73.0](https://github.com/dryvist/ansible-proxmox/compare/v2.72.0...v2.73.0) (2026-12-14)


### Features

* **media_lxc_features:** bind-mount the Immich library, cache and import staging ([#1567](https://github.com/dryvist/ansible-proxmox/issues/1567)) ([61e5961](https://github.com/dryvist/ansible-proxmox/commit/61e5961ee925d7b3ae0916d4257aa7e373044a58))

## [2.72.0](https://github.com/dryvist/ansible-proxmox/compare/v2.71.0...v2.72.0) (2026-12-14)


### Features

* **inventory:** move the photos replica pull to pve-w1700 ([#1563](https://github.com/dryvist/ansible-proxmox/issues/1563)) ([c62521b](https://github.com/dryvist/ansible-proxmox/commit/c62521b3b1409f656eb537dd0ca1c9386b56e6ef))

## [2.71.0](https://github.com/dryvist/ansible-proxmox/compare/v2.70.0...v2.71.0) (2026-12-13)


### Features

* **sanoid:** keep one monthly snapshot of the backups dataset ([#1560](https://github.com/dryvist/ansible-proxmox/issues/1560)) ([791ad23](https://github.com/dryvist/ansible-proxmox/commit/791ad2381c8bceccae82e55edfe149bff0af8f49))

## [2.70.0](https://github.com/dryvist/ansible-proxmox/compare/v2.69.0...v2.70.0) (2026-12-13)


### Features

* **ssh_ca_trust:** filter supported post-quantum key exchanges ([#1557](https://github.com/dryvist/ansible-proxmox/issues/1557)) ([7e9ed23](https://github.com/dryvist/ansible-proxmox/commit/7e9ed23906155b7a989e63d053d0d67705b74d56))
* **swap:** use uncapped quarter-RAM zram ([#1555](https://github.com/dryvist/ansible-proxmox/issues/1555)) ([c476704](https://github.com/dryvist/ansible-proxmox/commit/c476704a8a07cde82365b7f537c26f49d48066c6))


### Bug Fixes

* remove the zram size cap ([c476704](https://github.com/dryvist/ansible-proxmox/commit/c476704a8a07cde82365b7f537c26f49d48066c6))

## [2.69.0](https://github.com/dryvist/ansible-proxmox/compare/v2.68.0...v2.69.0) (2026-12-13)


### Features

* **backups:** back up stop-mode tagged guests in companion stop jobs ([#1552](https://github.com/dryvist/ansible-proxmox/issues/1552)) ([04f2372](https://github.com/dryvist/ansible-proxmox/commit/04f23725be0c914d905aacb9f866f921739554d1))

## [2.68.0](https://github.com/dryvist/ansible-proxmox/compare/v2.67.0...v2.68.0) (2026-12-13)


### Features

* **pve_backup_jobs:** select a job's guests by tofu tag ([#1549](https://github.com/dryvist/ansible-proxmox/issues/1549)) ([bff9b78](https://github.com/dryvist/ansible-proxmox/commit/bff9b78eb7f09e3bddabb91a731f162293db6901))

## [2.67.0](https://github.com/dryvist/ansible-proxmox/compare/v2.66.5...v2.67.0) (2026-12-09)


### Features

* **guest-snapshot:** snapshot one guest by VMID via the PVE API ([#1539](https://github.com/dryvist/ansible-proxmox/issues/1539)) ([fd03e8c](https://github.com/dryvist/ansible-proxmox/commit/fd03e8c1bcb114e4a7cc28f92898deda6bf5ca5e))
* **llm_model_store_seed:** seed safetensors catalog entries from the pinned Hub tree ([#1540](https://github.com/dryvist/ansible-proxmox/issues/1540)) ([1ee4841](https://github.com/dryvist/ansible-proxmox/commit/1ee48418cacdc29c8b8cc0c8c48c405ed08b79ed))
* **media_lxc_features:** add freellmapi container features ([#1541](https://github.com/dryvist/ansible-proxmox/issues/1541)) ([fb50f93](https://github.com/dryvist/ansible-proxmox/commit/fb50f93bea9359132e7aa638d547e88800b4aeed))


### Bug Fixes

* **inventory:** keep a week of daily snapshots on bulk/backups ([#1531](https://github.com/dryvist/ansible-proxmox/issues/1531)) ([06240a8](https://github.com/dryvist/ansible-proxmox/commit/06240a839f31020e50ad38916c4115c4bdd1216a))

## [2.66.5](https://github.com/dryvist/ansible-proxmox/compare/v2.66.4...v2.66.5) (2026-12-07)


### Bug Fixes

* **inventory:** back up FUSE guests on pve-w5900 in stop mode ([#1533](https://github.com/dryvist/ansible-proxmox/issues/1533)) ([8967936](https://github.com/dryvist/ansible-proxmox/commit/8967936095caff0596429d24ca2b135c47849c16))

## [2.66.4](https://github.com/dryvist/ansible-proxmox/compare/v2.66.3...v2.66.4) (2026-12-07)


### Bug Fixes

* **local_identities:** write each ingress key on its own line ([#1528](https://github.com/dryvist/ansible-proxmox/issues/1528)) ([004ae72](https://github.com/dryvist/ansible-proxmox/commit/004ae7281a913bf95fb01737433ab7ebba3240b4))

## [2.66.3](https://github.com/dryvist/ansible-proxmox/compare/v2.66.2...v2.66.3) (2026-12-07)


### Bug Fixes

* converge sqlite3_rsync ingress (unzip, replica directory) ([#1525](https://github.com/dryvist/ansible-proxmox/issues/1525)) ([4418486](https://github.com/dryvist/ansible-proxmox/commit/4418486688c85f03c2905aae7353e386472dfe07))

## [2.66.2](https://github.com/dryvist/ansible-proxmox/compare/v2.66.1...v2.66.2) (2026-12-05)


### Bug Fixes

* **local_identities:** accept any replica name in the sqlite3_rsync check ([#1510](https://github.com/dryvist/ansible-proxmox/issues/1510)) ([9b9c066](https://github.com/dryvist/ansible-proxmox/commit/9b9c066eec9c926e5211006a985205640db03a60))

## [2.66.1](https://github.com/dryvist/ansible-proxmox/compare/v2.66.0...v2.66.1) (2026-12-04)


### Bug Fixes

* point homelab-contracts references at jpe-ansible ([#1503](https://github.com/dryvist/ansible-proxmox/issues/1503)) ([59abc9b](https://github.com/dryvist/ansible-proxmox/commit/59abc9b1c6d070e01f502536bba44e3d623069dc))

## [2.66.0](https://github.com/dryvist/ansible-proxmox/compare/v2.65.0...v2.66.0) (2026-12-03)


### Features

* sqlite3_rsync replica support for backup ingress ([#1499](https://github.com/dryvist/ansible-proxmox/issues/1499)) ([7ddc3ba](https://github.com/dryvist/ansible-proxmox/commit/7ddc3ba5044a89a7d2d69c67eefae3f1d0fd1e1f))

## [2.65.0](https://github.com/dryvist/ansible-proxmox/compare/v2.64.0...v2.65.0) (2026-11-30)


### Features

* **media_lxc_features:** add lidarr and audiobookshelf media containers ([#1491](https://github.com/dryvist/ansible-proxmox/issues/1491)) ([9250f13](https://github.com/dryvist/ansible-proxmox/commit/9250f13514e89cb2364e68b35d57d13495ea1c69))

## [2.64.0](https://github.com/dryvist/ansible-proxmox/compare/v2.63.1...v2.64.0) (2026-11-29)


### Features

* **media_lxc_features:** add lidarr and audiobookshelf media containers ([#1490](https://github.com/dryvist/ansible-proxmox/issues/1490)) ([12e4c79](https://github.com/dryvist/ansible-proxmox/commit/12e4c79089073c317fcc03c6464c29415f99fdf7))

## [2.63.1](https://github.com/dryvist/ansible-proxmox/compare/v2.63.0...v2.63.1) (2026-11-27)


### Bug Fixes

* **load_tofu:** publish each node's hardware class ([#1486](https://github.com/dryvist/ansible-proxmox/issues/1486)) ([459aaa9](https://github.com/dryvist/ansible-proxmox/commit/459aaa9735ebed0ae03f7a04e1a5cf95ce1cb2c7))

## [2.63.0](https://github.com/dryvist/ansible-proxmox/compare/v2.62.3...v2.63.0) (2026-11-25)


### Features

* **pve_node_exporter:** export sanoid and syncoid systemd unit state ([#1478](https://github.com/dryvist/ansible-proxmox/issues/1478)) ([f3af013](https://github.com/dryvist/ansible-proxmox/commit/f3af013ff407898b873301c023d22b1d2fa36e88))
* **pve_node_exporter:** export ZFS compression ratio, logical used and refquota ([#1477](https://github.com/dryvist/ansible-proxmox/issues/1477)) ([7862106](https://github.com/dryvist/ansible-proxmox/commit/78621063938ffd664d24129fc7e1dbd1fc4ae98c))

## [2.62.3](https://github.com/dryvist/ansible-proxmox/compare/v2.62.2...v2.62.3) (2026-11-24)


### Bug Fixes

* **benchmark-client:** pin scipy with gbench instead of evals extra ([#1473](https://github.com/dryvist/ansible-proxmox/issues/1473)) ([40fa4de](https://github.com/dryvist/ansible-proxmox/commit/40fa4dee26e70403a8ffd268ddf1b66c57c6c4a8))

## [2.62.2](https://github.com/dryvist/ansible-proxmox/compare/v2.62.1...v2.62.2) (2026-11-24)


### Bug Fixes

* **benchmark-client:** install gbench evals extra with scipy ([#1471](https://github.com/dryvist/ansible-proxmox/issues/1471)) ([0f59d72](https://github.com/dryvist/ansible-proxmox/commit/0f59d72bb14a1823f605f05cdbe10f00241bb5b4))

## [2.62.1](https://github.com/dryvist/ansible-proxmox/compare/v2.62.0...v2.62.1) (2026-11-24)


### Bug Fixes

* **benchmark-client:** pin and install transformers with gbench ([#1468](https://github.com/dryvist/ansible-proxmox/issues/1468)) ([53d76fa](https://github.com/dryvist/ansible-proxmox/commit/53d76fa0f5fb17bcf848759ac584877fe5e534b5))

## [2.62.0](https://github.com/dryvist/ansible-proxmox/compare/v2.61.2...v2.62.0) (2026-11-23)


### Features

* **benchmark-client:** install gbench and bubblewrap ([#1465](https://github.com/dryvist/ansible-proxmox/issues/1465)) ([9b77a99](https://github.com/dryvist/ansible-proxmox/commit/9b77a99df1f05b10f648c0a0bf00f42a3ffccc0f))

## [2.61.2](https://github.com/dryvist/ansible-proxmox/compare/v2.61.1...v2.61.2) (2026-11-23)


### Bug Fixes

* **llm_model_store_seed:** create the subdirectory of a nested GGUF path ([#1462](https://github.com/dryvist/ansible-proxmox/issues/1462)) ([2f36008](https://github.com/dryvist/ansible-proxmox/commit/2f36008e7e3c2977d2b3c75750cb921e3625ad32))

## [2.61.1](https://github.com/dryvist/ansible-proxmox/compare/v2.61.0...v2.61.1) (2026-11-23)


### Bug Fixes

* **ci:** re-review edited descriptions and follow v2 for the CI fix ([#1453](https://github.com/dryvist/ansible-proxmox/issues/1453)) ([130fee3](https://github.com/dryvist/ansible-proxmox/commit/130fee31d5ef9096a11d6d25dbfa7b3fd2e92124))

## [2.61.0](https://github.com/dryvist/ansible-proxmox/compare/v2.60.0...v2.61.0) (2026-11-22)


### Features

* **pve_backup_jobs:** add a backup job for the runner guest ([#1449](https://github.com/dryvist/ansible-proxmox/issues/1449)) ([b9e1e3b](https://github.com/dryvist/ansible-proxmox/commit/b9e1e3bb342e43164899d0f2dc3e52cd80e122fb))

## [2.60.0](https://github.com/dryvist/ansible-proxmox/compare/v2.59.1...v2.60.0) (2026-11-21)


### Features

* **guest-recovery:** add a backup-release mode for a container held by vzdump ([#1438](https://github.com/dryvist/ansible-proxmox/issues/1438)) ([d3c4ac1](https://github.com/dryvist/ansible-proxmox/commit/d3c4ac1ddf8388a2e14f54dd0d8cef7a63ce6404))

## [2.59.1](https://github.com/dryvist/ansible-proxmox/compare/v2.59.0...v2.59.1) (2026-11-21)


### Bug Fixes

* **pve_backup_jobs:** disable three declared backup jobs ([#1431](https://github.com/dryvist/ansible-proxmox/issues/1431)) ([aa47fcf](https://github.com/dryvist/ansible-proxmox/commit/aa47fcf6ee3bc4276043b2e1ecfa40ac1654db88))

## [2.59.0](https://github.com/dryvist/ansible-proxmox/compare/v2.58.0...v2.59.0) (2026-11-21)


### Features

* **syncoid:** abort declared interrupted replica receives ([#1426](https://github.com/dryvist/ansible-proxmox/issues/1426)) ([61d8bc1](https://github.com/dryvist/ansible-proxmox/commit/61d8bc175e6f404bfa9fa42cb5f06f4dc39a9639))

## [2.58.0](https://github.com/dryvist/ansible-proxmox/compare/v2.57.0...v2.58.0) (2026-11-21)


### Features

* **syncoid:** own tag for the retired replica snapshot tasks ([#1421](https://github.com/dryvist/ansible-proxmox/issues/1421)) ([8312581](https://github.com/dryvist/ansible-proxmox/commit/83125814b7c81492a8b3ccdf1afe03b76a4bb14e))

## [2.57.0](https://github.com/dryvist/ansible-proxmox/compare/v2.56.0...v2.57.0) (2026-11-20)


### Features

* **pve_backup_jobs:** exclude the backup server guest on its own node ([#1417](https://github.com/dryvist/ansible-proxmox/issues/1417)) ([0744aad](https://github.com/dryvist/ansible-proxmox/commit/0744aad5845ef73e8d59be161207b63dcb6ab7ce))
* **sanoid:** add a seven-daily replica class and reassign two replicas ([#1418](https://github.com/dryvist/ansible-proxmox/issues/1418)) ([4610056](https://github.com/dryvist/ansible-proxmox/commit/4610056b70583a4529870765b86fc7ac33e2a2af))

## [2.56.0](https://github.com/dryvist/ansible-proxmox/compare/v2.55.1...v2.56.0) (2026-11-20)


### Features

* **pve_backup_jobs:** add a single-guest backup job ([#1413](https://github.com/dryvist/ansible-proxmox/issues/1413)) ([91236d9](https://github.com/dryvist/ansible-proxmox/commit/91236d903b834f994d19bc2ab9f9329795f4bc21))


### Bug Fixes

* **pve_backup_jobs:** default node backup jobs to legacy change detection ([#1411](https://github.com/dryvist/ansible-proxmox/issues/1411)) ([edabdf6](https://github.com/dryvist/ansible-proxmox/commit/edabdf6baded9b5157a45f4f6d671731bd9381e1))

## [2.55.1](https://github.com/dryvist/ansible-proxmox/compare/v2.55.0...v2.55.1) (2026-11-20)


### Bug Fixes

* **pve_backup_jobs:** declare one more exclusion on a node job ([#1409](https://github.com/dryvist/ansible-proxmox/issues/1409)) ([9ac9a55](https://github.com/dryvist/ansible-proxmox/commit/9ac9a5525a453af199891190212fa06456a382f1))
* **pve_backup_jobs:** scope node backup jobs to resolvable exclusions ([#1407](https://github.com/dryvist/ansible-proxmox/issues/1407)) ([1ae94d4](https://github.com/dryvist/ansible-proxmox/commit/1ae94d4b4b6ebe0c69a5f1f39caccaa858fc1a81))

## [2.55.0](https://github.com/dryvist/ansible-proxmox/compare/v2.54.2...v2.55.0) (2026-11-20)


### Features

* **pve_backup_jobs:** enable two more node backup jobs ([#1403](https://github.com/dryvist/ansible-proxmox/issues/1403)) ([d3d9516](https://github.com/dryvist/ansible-proxmox/commit/d3d9516db2050851f9ecf2ea08873e004393560c))

## [2.54.2](https://github.com/dryvist/ansible-proxmox/compare/v2.54.1...v2.54.2) (2026-11-20)


### Bug Fixes

* **syncoid:** replace retired replica snapshot list ([#1401](https://github.com/dryvist/ansible-proxmox/issues/1401)) ([df63a0a](https://github.com/dryvist/ansible-proxmox/commit/df63a0a39d1c87742f3f32bba41ed10c56bc627d))

## [2.54.1](https://github.com/dryvist/ansible-proxmox/compare/v2.54.0...v2.54.1) (2026-11-20)


### Bug Fixes

* **storage:** set the replica tree quota input to 1979G ([28286ca](https://github.com/dryvist/ansible-proxmox/commit/28286ca10fe649fc0a13f5026bab828d0d071800))

## [2.54.0](https://github.com/dryvist/ansible-proxmox/compare/v2.53.0...v2.54.0) (2026-11-20)


### Features

* **storage:** add three dataset reservations ([#1395](https://github.com/dryvist/ansible-proxmox/issues/1395)) ([d8298e9](https://github.com/dryvist/ansible-proxmox/commit/d8298e995aced69abf76dc956ad4ce2f393ea13b))
* **storage:** reserve space for three guest root filesystems on the bulk pool ([d8298e9](https://github.com/dryvist/ansible-proxmox/commit/d8298e995aced69abf76dc956ad4ce2f393ea13b))

## [2.53.0](https://github.com/dryvist/ansible-proxmox/compare/v2.52.1...v2.53.0) (2026-11-20)


### Features

* **syncoid:** remove declared replica snapshots ([#1392](https://github.com/dryvist/ansible-proxmox/issues/1392)) ([cff607e](https://github.com/dryvist/ansible-proxmox/commit/cff607eada8f74f08d94371ee9dee289d0ec890c))

## [2.52.1](https://github.com/dryvist/ansible-proxmox/compare/v2.52.0...v2.52.1) (2026-11-20)


### Bug Fixes

* **guest-recovery:** pick the recovery path from the live guest type ([#1384](https://github.com/dryvist/ansible-proxmox/issues/1384)) ([02852f9](https://github.com/dryvist/ansible-proxmox/commit/02852f90aa1597e7b4b3b7e494122c6110c14be2))
* **pve_node_exporter:** gate the snapshot collector assert at task level ([#1383](https://github.com/dryvist/ansible-proxmox/issues/1383)) ([74a215a](https://github.com/dryvist/ansible-proxmox/commit/74a215a18cedd2d53b2f793c308ed551bf5a521a))
* **syncoid:** resolve system binaries first in the restore check ([#1385](https://github.com/dryvist/ansible-proxmox/issues/1385)) ([8fb39b4](https://github.com/dryvist/ansible-proxmox/commit/8fb39b42f39e5852c391c445fbdd8c596a9d4edd))

## [2.52.0](https://github.com/dryvist/ansible-proxmox/compare/v2.51.0...v2.52.0) (2026-11-20)


### Features

* **pve_node_exporter:** add opt-in snapshot creation collector ([#1379](https://github.com/dryvist/ansible-proxmox/issues/1379)) ([fe1fe7c](https://github.com/dryvist/ansible-proxmox/commit/fe1fe7cb85af31bd30ddc148843310ad0bb35044))


### Bug Fixes

* **guest-recovery:** load the OpenTofu host data before the Proxmox play ([#1381](https://github.com/dryvist/ansible-proxmox/issues/1381)) ([a80e0b2](https://github.com/dryvist/ansible-proxmox/commit/a80e0b2fc73f45d92b10b87d7adc18cb19ade093))

## [2.51.0](https://github.com/dryvist/ansible-proxmox/compare/v2.50.0...v2.51.0) (2026-11-20)


### Features

* **pve_node_exporter:** export the ZFS written property per dataset ([#1372](https://github.com/dryvist/ansible-proxmox/issues/1372)) ([ca6e678](https://github.com/dryvist/ansible-proxmox/commit/ca6e6786375a83f76459828d9b14afe4829c7449))


### Bug Fixes

* **ssh_ca_trust:** bound each LXC pct exec and skip containers without a host key ([#1375](https://github.com/dryvist/ansible-proxmox/issues/1375)) ([bac6c2a](https://github.com/dryvist/ansible-proxmox/commit/bac6c2a32734c073cae427fde8a7e6b28ea857f7))

## [2.50.0](https://github.com/dryvist/ansible-proxmox/compare/v2.49.0...v2.50.0) (2026-11-17)


### Features

* **ci:** replace the CI Fix caller with a dispatch-only OpenHands caller ([#1369](https://github.com/dryvist/ansible-proxmox/issues/1369)) ([36cf159](https://github.com/dryvist/ansible-proxmox/commit/36cf159c02addc8e3d7b8b297663119f8010cf16))

## [2.49.0](https://github.com/dryvist/ansible-proxmox/compare/v2.48.0...v2.49.0) (2026-11-16)


### Features

* **agent:** opencode-local run j-691f7d390273337b ([0dd09b1](https://github.com/dryvist/ansible-proxmox/commit/0dd09b1c00e785e7c74a25b27f2452301caebefb))


### Bug Fixes

* **sanoid:** read pvesr guests before syncoid_jobs is evaluated ([#1366](https://github.com/dryvist/ansible-proxmox/issues/1366)) ([0dd09b1](https://github.com/dryvist/ansible-proxmox/commit/0dd09b1c00e785e7c74a25b27f2452301caebefb))

## [2.48.0](https://github.com/dryvist/ansible-proxmox/compare/v2.47.1...v2.48.0) (2026-11-16)


### Features

* **agent:** autonomous opencode-local run j-674ed74e26c18143 ([#1359](https://github.com/dryvist/ansible-proxmox/issues/1359)) ([4415e5e](https://github.com/dryvist/ansible-proxmox/commit/4415e5ef12db0b6fd9e28cb484c51d5a1265120b))
* **agent:** autonomous opencode-local run j-8587e756e20d963d ([#1355](https://github.com/dryvist/ansible-proxmox/issues/1355)) ([50ab3f0](https://github.com/dryvist/ansible-proxmox/commit/50ab3f00c52594c164aa5865924243015758e957))
* **agent:** autonomous opencode-local run j-b878a6991d987292 ([#1357](https://github.com/dryvist/ansible-proxmox/issues/1357)) ([c59ab0e](https://github.com/dryvist/ansible-proxmox/commit/c59ab0e767207fb5bdfb377271987c1e4a25eda6))
* **agent:** opencode-local run j-41b9b9d4689fed0c ([e87c08d](https://github.com/dryvist/ansible-proxmox/commit/e87c08d978774327f485c8deeb4a01792c164bf3))
* **agent:** opencode-local run j-674ed74e26c18143 ([4415e5e](https://github.com/dryvist/ansible-proxmox/commit/4415e5ef12db0b6fd9e28cb484c51d5a1265120b))
* **agent:** opencode-local run j-8587e756e20d963d ([50ab3f0](https://github.com/dryvist/ansible-proxmox/commit/50ab3f00c52594c164aa5865924243015758e957))
* **agent:** opencode-local run j-b878a6991d987292 ([c59ab0e](https://github.com/dryvist/ansible-proxmox/commit/c59ab0e767207fb5bdfb377271987c1e4a25eda6))
* **pve_textfile_collectors:** export space for every replica dataset ([#1353](https://github.com/dryvist/ansible-proxmox/issues/1353)) ([ca89e09](https://github.com/dryvist/ansible-proxmox/commit/ca89e09f94e689adef3cee4afcaf19fecfb61fae))

## [2.47.1](https://github.com/dryvist/ansible-proxmox/compare/v2.47.0...v2.47.1) (2026-11-16)


### Bug Fixes

* **syncoid:** skip only guests with an existing pvesr job ([#1347](https://github.com/dryvist/ansible-proxmox/issues/1347)) ([ae06163](https://github.com/dryvist/ansible-proxmox/commit/ae06163bc637ff4b92528815945776ec36d1d555))

## [2.47.0](https://github.com/dryvist/ansible-proxmox/compare/v2.46.0...v2.47.0) (2026-11-14)


### Features

* **llm_model_store_seed:** place an optional projector file beside the model ([#1332](https://github.com/dryvist/ansible-proxmox/issues/1332)) ([9ca161e](https://github.com/dryvist/ansible-proxmox/commit/9ca161e5b5236bbbc203271fed1ea46360da213d))

## [2.46.0](https://github.com/dryvist/ansible-proxmox/compare/v2.45.0...v2.46.0) (2026-11-14)


### Features

* **pve_backup_jobs:** metadata change detection for container backups ([#1309](https://github.com/dryvist/ansible-proxmox/issues/1309)) ([79a0307](https://github.com/dryvist/ansible-proxmox/commit/79a0307fab90d4814e8c6e2ec0c2c70485e39c83))
* **pve_ha:** verify live HA node-affinity matches replication targets ([#1304](https://github.com/dryvist/ansible-proxmox/issues/1304)) ([a855f64](https://github.com/dryvist/ansible-proxmox/commit/a855f64ac27556ed254e380c0ab4160e5c474846))
* **pve_host_network:** declare corosync link1 addresses ([#1306](https://github.com/dryvist/ansible-proxmox/issues/1306)) ([6c92a73](https://github.com/dryvist/ansible-proxmox/commit/6c92a73c1722f8ceb0f4914f0a1842dc7b014c48))
* **pve_network_maintenance:** disarm HA and pause backups around network maintenance ([#1310](https://github.com/dryvist/ansible-proxmox/issues/1310)) ([4d748a7](https://github.com/dryvist/ansible-proxmox/commit/4d748a7c3cd4cde726e57597c5232555644a6f0e))
* **ssh_ca_trust:** push CA trust and host certificates into NixOS containers ([#1321](https://github.com/dryvist/ansible-proxmox/issues/1321)) ([05063c5](https://github.com/dryvist/ansible-proxmox/commit/05063c54064e0b4cbef972f264d7508cac2bd10d))
* **syncoid:** object-store replica restore check ([#1299](https://github.com/dryvist/ansible-proxmox/issues/1299)) ([5964bfc](https://github.com/dryvist/ansible-proxmox/commit/5964bfc12f2a1df92fec6048099a03a508127ad5))
* **syncoid:** pull root-pool guest disks that have no pvesr replica ([#1311](https://github.com/dryvist/ansible-proxmox/issues/1311)) ([4874e1e](https://github.com/dryvist/ansible-proxmox/commit/4874e1eabde242a0ba74d52523e03314eb340bd3))


### Bug Fixes

* **benchmark-client:** full image reference for the vLLM client ([#1330](https://github.com/dryvist/ansible-proxmox/issues/1330)) ([cb04bd9](https://github.com/dryvist/ansible-proxmox/commit/cb04bd9eb8ee8546501dbf6937b582be6a79c082))
* **ci:** raise the CI-fix daily run limit ([#1327](https://github.com/dryvist/ansible-proxmox/issues/1327)) ([88dccb1](https://github.com/dryvist/ansible-proxmox/commit/88dccb1f0c3d1938970e3e24a7a0e41e5ed255ba))
* **ci:** scope CI Gate cancellation to pull_request runs and add Merge Gate timeout ([#1314](https://github.com/dryvist/ansible-proxmox/issues/1314)) ([999ab97](https://github.com/dryvist/ansible-proxmox/commit/999ab97b31b38d913e64f6bfe7ce6681b98b0901))
* **crash_diagnostics:** install memtest on every resolvable ESP without fstab writes ([#1305](https://github.com/dryvist/ansible-proxmox/issues/1305)) ([f83c11a](https://github.com/dryvist/ansible-proxmox/commit/f83c11a70565dac4a271a338ba0d48ed21be29ad))
* **pve_ha:** rate-limit pvesr replication jobs to 50 MB/s by default ([#1308](https://github.com/dryvist/ansible-proxmox/issues/1308)) ([e9cbde8](https://github.com/dryvist/ansible-proxmox/commit/e9cbde86b34d4aa37b14c4eb026ef0eedf83819e))
* **syncoid:** skip guests with any declared pvesr replication target ([#1318](https://github.com/dryvist/ansible-proxmox/issues/1318)) ([49f7a8f](https://github.com/dryvist/ansible-proxmox/commit/49f7a8f184ebcdf872fc4590124da8f18fc4f790))

## [2.45.0](https://github.com/dryvist/ansible-proxmox/compare/v2.44.0...v2.45.0) (2026-11-11)


### Features

* **agent:** zcode run j-ef69b7a659ec7a84 ([56bfba2](https://github.com/dryvist/ansible-proxmox/commit/56bfba2be4e844306ac05d10f03886aefcfe413f))


### Bug Fixes

* replace private names with role words ([#1297](https://github.com/dryvist/ansible-proxmox/issues/1297)) ([56bfba2](https://github.com/dryvist/ansible-proxmox/commit/56bfba2be4e844306ac05d10f03886aefcfe413f))

## [2.44.0](https://github.com/dryvist/ansible-proxmox/compare/v2.43.0...v2.44.0) (2026-11-11)


### Features

* **agent:** autonomous zcode run j-d1857f4fc09a673e ([#1300](https://github.com/dryvist/ansible-proxmox/issues/1300)) ([8ef6e66](https://github.com/dryvist/ansible-proxmox/commit/8ef6e66f4d71b8083d0aa8ee0b5cfc364bbd656b))

## [2.43.0](https://github.com/dryvist/ansible-proxmox/compare/v2.42.4...v2.43.0) (2026-11-09)


### Features

* **monitoring:** export per-dataset ZFS usage from the Proxmox nodes ([#1290](https://github.com/dryvist/ansible-proxmox/issues/1290)) ([ca78c46](https://github.com/dryvist/ansible-proxmox/commit/ca78c46d4ff180904c74a7c02962883d95c02aa5))

## [2.42.4](https://github.com/dryvist/ansible-proxmox/compare/v2.42.3...v2.42.4) (2026-11-09)


### Bug Fixes

* **sanoid:** keep the newest replicated snapshot on replica targets ([#1287](https://github.com/dryvist/ansible-proxmox/issues/1287)) ([4a7f76c](https://github.com/dryvist/ansible-proxmox/commit/4a7f76c7b7501b2345d29e888505d01f48ebace0))

## [2.42.3](https://github.com/dryvist/ansible-proxmox/compare/v2.42.2...v2.42.3) (2026-11-09)


### Bug Fixes

* **storage:** replica retention classes, quota input and no peer root-pool replication ([#1283](https://github.com/dryvist/ansible-proxmox/issues/1283)) ([789618e](https://github.com/dryvist/ansible-proxmox/commit/789618e7a89b11ba3289e3cf67b91910b1b5293e))

## [2.42.2](https://github.com/dryvist/ansible-proxmox/compare/v2.42.1...v2.42.2) (2026-11-07)


### Bug Fixes

* **ci:** run the AI merge gate reviews on the review runner ([#1278](https://github.com/dryvist/ansible-proxmox/issues/1278)) ([14feaaa](https://github.com/dryvist/ansible-proxmox/commit/14feaaaed62e11a8eff5b397ee1c59ad32cad957))

## [2.42.1](https://github.com/dryvist/ansible-proxmox/compare/v2.42.0...v2.42.1) (2026-11-07)


### Bug Fixes

* **ci:** require agent platform conformance ([86228b3](https://github.com/dryvist/ansible-proxmox/commit/86228b30f689d28f4e4b609a3cfb90f07bad5df9))

## [2.42.0](https://github.com/dryvist/ansible-proxmox/compare/v2.41.0...v2.42.0) (2026-11-04)


### Features

* **oci_app_upgrade:** replace an OCI LXC image in place, keeping its volumes ([#1258](https://github.com/dryvist/ansible-proxmox/issues/1258)) ([e9cd235](https://github.com/dryvist/ansible-proxmox/commit/e9cd2357ab4a9f27b85f1857df30a97d97ff9c8d))
* **syncoid:** report each replication job and run result to syslog ([#1246](https://github.com/dryvist/ansible-proxmox/issues/1246)) ([91a2c8a](https://github.com/dryvist/ansible-proxmox/commit/91a2c8a8380c2e44545e9d873677f6ba1ff0946d))

## [2.41.0](https://github.com/dryvist/ansible-proxmox/compare/v2.40.0...v2.41.0) (2026-11-04)


### Features

* **pve_backup_jobs:** exclude guests by tofu tag ([#1254](https://github.com/dryvist/ansible-proxmox/issues/1254)) ([b70e979](https://github.com/dryvist/ansible-proxmox/commit/b70e97980016ea039ffca70f39010fae2952fa2e))


### Bug Fixes

* **inventory:** drop the bulk/appdata override on pve-r540 ([#1251](https://github.com/dryvist/ansible-proxmox/issues/1251)) ([e3e3d11](https://github.com/dryvist/ansible-proxmox/commit/e3e3d1151d2cc9d6548ea94f1fa00762a1318e46))
* **pve_upgrade:** escape regex_search group reference ([#1256](https://github.com/dryvist/ansible-proxmox/issues/1256)) ([866c0b2](https://github.com/dryvist/ansible-proxmox/commit/866c0b24060a1e0d9a2e82ee95284a54c50d9af2))
* **zfs_pools:** stop reporting changed on unchanged quotas and cachefile ([#1253](https://github.com/dryvist/ansible-proxmox/issues/1253)) ([49adfc2](https://github.com/dryvist/ansible-proxmox/commit/49adfc2f31832d08bcc0cbde4034fb353fabab5c))

## [2.40.0](https://github.com/dryvist/ansible-proxmox/compare/v2.39.0...v2.40.0) (2026-11-03)


### Features

* **inventory:** reserve 64G for bulk/appdata on pve-r540 ([#1249](https://github.com/dryvist/ansible-proxmox/issues/1249)) ([8326731](https://github.com/dryvist/ansible-proxmox/commit/8326731cf9ad68c865f0348ac5ca619cfb272dd9))


### Bug Fixes

* **deps:** move the dev shell nixpkgs to nixpkgs-26.05-darwin ([#1244](https://github.com/dryvist/ansible-proxmox/issues/1244)) ([9b4ad58](https://github.com/dryvist/ansible-proxmox/commit/9b4ad58ef6586771f5897adf36632d427d7b38a2))
* **pve_backup_jobs:** enable guest backups on pve-r540 with name exclusions ([#1245](https://github.com/dryvist/ansible-proxmox/issues/1245)) ([241acbb](https://github.com/dryvist/ansible-proxmox/commit/241acbb31be4bd67d8642ac9bab67f84dfed495a))
* **pve_upgrade:** drain cross-vendor HA VMs cold instead of live-migrating ([#1242](https://github.com/dryvist/ansible-proxmox/issues/1242)) ([541e266](https://github.com/dryvist/ansible-proxmox/commit/541e266b09f1fd31bdda35e4d30e23a08617fab3))

## [2.39.0](https://github.com/dryvist/ansible-proxmox/compare/v2.38.1...v2.39.0) (2026-10-31)


### Features

* **zfs_pools:** require an explicit quota on every declared dataset ([#1208](https://github.com/dryvist/ansible-proxmox/issues/1208)) ([8beac97](https://github.com/dryvist/ansible-proxmox/commit/8beac978a251b57d325a71aa6d535f25ebfe29a4))


### Bug Fixes

* **postgres_standby:** keep the declared archive directory owner when syncing ([#1236](https://github.com/dryvist/ansible-proxmox/issues/1236)) ([24b300e](https://github.com/dryvist/ansible-proxmox/commit/24b300e5ad681f52964137da0a3412fbabe49b2c))
* **pve_backup_jobs:** back up dify in stop mode with prometheus ([#1237](https://github.com/dryvist/ansible-proxmox/issues/1237)) ([997a2ea](https://github.com/dryvist/ansible-proxmox/commit/997a2ea1546bf26b7a23161c623688aa9a4571f3))
* **pve_backup_jobs:** back up dify in the snapshot job ([#1238](https://github.com/dryvist/ansible-proxmox/issues/1238)) ([c948d05](https://github.com/dryvist/ansible-proxmox/commit/c948d05ab878378af003e6c3720193678035bd5f))
* **pve_notifications:** split the ntfy title into a stable name and detail ([#1239](https://github.com/dryvist/ansible-proxmox/issues/1239)) ([50410f3](https://github.com/dryvist/ansible-proxmox/commit/50410f397ddd17600821f18370dabcccd2dcf477))

## [2.38.1](https://github.com/dryvist/ansible-proxmox/compare/v2.38.0...v2.38.1) (2026-10-29)


### Bug Fixes

* **schedules:** move scheduled jobs off the grid ([#1232](https://github.com/dryvist/ansible-proxmox/issues/1232)) ([bbd8018](https://github.com/dryvist/ansible-proxmox/commit/bbd8018600a6866ffd6943dbc3aae8f3246a8a8f))

## [2.38.0](https://github.com/dryvist/ansible-proxmox/compare/v2.37.0...v2.38.0) (2026-10-29)


### Features

* **ansible-runner:** use pinned shared runner ([#1230](https://github.com/dryvist/ansible-proxmox/issues/1230)) ([a56b4d2](https://github.com/dryvist/ansible-proxmox/commit/a56b4d2d98536ebd1b1a50b9f3c2c2ba93efdef7))
* **inventory:** snapshot jdrive on the storage node and pull its replica to the backup node ([#1218](https://github.com/dryvist/ansible-proxmox/issues/1218)) ([59cabb2](https://github.com/dryvist/ansible-proxmox/commit/59cabb281fd8569c87b1c3ff5b044727b83550e9))
* **pve_backup_jobs:** select backup job guests by name ([#1222](https://github.com/dryvist/ansible-proxmox/issues/1222)) ([1591221](https://github.com/dryvist/ansible-proxmox/commit/159122163df1f8d9af49b1b262bb765190ef45ed))
* **swap:** replace ZFS zvol swap with zram on every node ([#1216](https://github.com/dryvist/ansible-proxmox/issues/1216)) ([de08697](https://github.com/dryvist/ansible-proxmox/commit/de08697fed9c4340527e84c196d4bc89c6beab75))


### Bug Fixes

* **inventory:** exclude prometheus from the w5900 snapshot backup job ([#1221](https://github.com/dryvist/ansible-proxmox/issues/1221)) ([36ee676](https://github.com/dryvist/ansible-proxmox/commit/36ee676bbe75c2622fc45ee9d4e4064b3f708cd9))
* **media_lxc_features:** remount NFS mounts whose declared source changed ([#1226](https://github.com/dryvist/ansible-proxmox/issues/1226)) ([5b63891](https://github.com/dryvist/ansible-proxmox/commit/5b6389102ff46db38ee5ea93114a1322f3348c01))
* **nas_storage:** clear share files on nodes with no declared share ([#1228](https://github.com/dryvist/ansible-proxmox/issues/1228)) ([4fca8ba](https://github.com/dryvist/ansible-proxmox/commit/4fca8ba6d8026dd0ad1de3db306440a5356cab8c))
* **nas_storage:** include each Samba share file explicitly ([#1225](https://github.com/dryvist/ansible-proxmox/issues/1225)) ([3cb135f](https://github.com/dryvist/ansible-proxmox/commit/3cb135f7d33a5921454ed08d342ab7015896f2e0))
* **nas_storage:** remove share files for undeclared shares ([#1227](https://github.com/dryvist/ansible-proxmox/issues/1227)) ([2ce8523](https://github.com/dryvist/ansible-proxmox/commit/2ce85237db8e4fa4d32a627ca8697be94d3675e3))
* **swap:** destroy the legacy swap zvol together with its snapshots ([#1219](https://github.com/dryvist/ansible-proxmox/issues/1219)) ([4ffd72d](https://github.com/dryvist/ansible-proxmox/commit/4ffd72df11f69c5afe8495346153a6154f16b8d4))
* **zfs_pools:** make the zfs_bulk_node_datasets tag run its pool-presence prerequisites ([#1217](https://github.com/dryvist/ansible-proxmox/issues/1217)) ([1e2d93c](https://github.com/dryvist/ansible-proxmox/commit/1e2d93cd8a8ca16bec4b685f183f3f8153bf4a53))
* **zfs_pools:** skip NFS permission checks for unmounted datasets in check mode ([#1224](https://github.com/dryvist/ansible-proxmox/issues/1224)) ([b2350a5](https://github.com/dryvist/ansible-proxmox/commit/b2350a50ee319983fd53d5667e7eb1a93c394c47))
* **zfs_pools:** skip per-dataset steps for pending datasets in check mode ([#1223](https://github.com/dryvist/ansible-proxmox/issues/1223)) ([c38dbdb](https://github.com/dryvist/ansible-proxmox/commit/c38dbdbc73109c59d095d1b3b03e8de19beb132f))
* **zfs_pools:** tolerate not-yet-created datasets in check mode ([#1220](https://github.com/dryvist/ansible-proxmox/issues/1220)) ([848ee62](https://github.com/dryvist/ansible-proxmox/commit/848ee62f8b73d2eeac254f47a1bebad0d8a1dbce))

## [2.37.0](https://github.com/dryvist/ansible-proxmox/compare/v2.36.0...v2.37.0) (2026-10-28)


### Features

* **hardware_facts:** add a read-only, parameterized hardware facts playbook ([#1180](https://github.com/dryvist/ansible-proxmox/issues/1180)) ([6cae816](https://github.com/dryvist/ansible-proxmox/commit/6cae816d27ab7e9e7160e76736f3e059068e623d))
* **inventory:** enable host-admin login on pve-r540 and pve-w1700 ([695c7f1](https://github.com/dryvist/ansible-proxmox/commit/695c7f1524e14f6cbd58abe4d4a4393b9fe703b5))
* **inventory:** enable host-admin login on pve-r710 ([#1186](https://github.com/dryvist/ansible-proxmox/issues/1186)) ([d643f37](https://github.com/dryvist/ansible-proxmox/commit/d643f37f73b4ea4ddae8a38c3129e5f705237008))
* **inventory:** enable host-admin login on two more nodes ([#1183](https://github.com/dryvist/ansible-proxmox/issues/1183)) ([695c7f1](https://github.com/dryvist/ansible-proxmox/commit/695c7f1524e14f6cbd58abe4d4a4393b9fe703b5))
* **local_identities:** add the read-only ai-diag account for trusted AI sessions ([#1181](https://github.com/dryvist/ansible-proxmox/issues/1181)) ([59699c3](https://github.com/dryvist/ansible-proxmox/commit/59699c34d333d35f7bb59cab7547b70099dd3357))
* **pve_backup_jobs:** back up guests to a PBS storage per node ([#1189](https://github.com/dryvist/ansible-proxmox/issues/1189)) ([a4e00d0](https://github.com/dryvist/ansible-proxmox/commit/a4e00d07b4c51bab0c73a312cdd0ded9a4515ccb))
* **pve_backup_jobs:** enable the guests-pve-w5900 backup job ([#1201](https://github.com/dryvist/ansible-proxmox/issues/1201)) ([9644e58](https://github.com/dryvist/ansible-proxmox/commit/9644e582c1b63baeba41fa595c805f36b530378c))
* **pve_backup_jobs:** manage the PBS storage and jobs ([#1192](https://github.com/dryvist/ansible-proxmox/issues/1192)) ([cb194eb](https://github.com/dryvist/ansible-proxmox/commit/cb194eb320a408eeae5e9d33dbefff4da659ed28))
* **pve_backup_jobs:** name exclusions, UTC window schedules and an upgrade vzdump wait ([#1203](https://github.com/dryvist/ansible-proxmox/issues/1203)) ([4fe0608](https://github.com/dryvist/ansible-proxmox/commit/4fe0608c4bc68d9394f9320c80360640b91edf4e))
* **pve_host_network:** render extra routed interfaces ([#1185](https://github.com/dryvist/ansible-proxmox/issues/1185)) ([5113e33](https://github.com/dryvist/ansible-proxmox/commit/5113e33ef838f6908b525233bd5f12fb130aaa1c))
* **pve_lxc_datastore_mount:** bind-mount host datasets into LXCs as root ([#1190](https://github.com/dryvist/ansible-proxmox/issues/1190)) ([10bfae6](https://github.com/dryvist/ansible-proxmox/commit/10bfae649b09922f140d855862dcb254c86da560))
* **sanoid:** snapshot and replicate home videos, photos and music ([#1210](https://github.com/dryvist/ansible-proxmox/issues/1210)) ([588f80d](https://github.com/dryvist/ansible-proxmox/commit/588f80d04efc1ab74c89e6ca7f1c8947f0202a33))
* **ssh_ca_trust:** push client-CA trust into SSH-reached VMs via the guest agent ([#1178](https://github.com/dryvist/ansible-proxmox/issues/1178)) ([c471120](https://github.com/dryvist/ansible-proxmox/commit/c47112097057398d2a80f0aa8d5e638a67834e63))
* **syncoid:** pull the DR server's primary datasets onto the storage server ([#1207](https://github.com/dryvist/ansible-proxmox/issues/1207)) ([d9fc95f](https://github.com/dryvist/ansible-proxmox/commit/d9fc95f7bb2aaa5b7e339106a1c09c2801992e61))
* **zfs_pools:** cap guest and app-state datasets with quotas ([#1206](https://github.com/dryvist/ansible-proxmox/issues/1206)) ([4fc2e32](https://github.com/dryvist/ansible-proxmox/commit/4fc2e323c929f1dd10476c0ee8f9442e165b656b))
* **zfs_pools:** cap rpool guest data on pve-r540 ([#1187](https://github.com/dryvist/ansible-proxmox/issues/1187)) ([cdf7213](https://github.com/dryvist/ansible-proxmox/commit/cdf72138d84d54fb5a755a62f2041a8262818752))
* **zfs-metrics:** expose bounded dataset space accounting ([#1169](https://github.com/dryvist/ansible-proxmox/issues/1169)) ([f864487](https://github.com/dryvist/ansible-proxmox/commit/f864487c7dd5fcdb529b49fc99d6f4624f0ad53c))


### Bug Fixes

* disable BMC console targets by default ([#1172](https://github.com/dryvist/ansible-proxmox/issues/1172)) ([f82b258](https://github.com/dryvist/ansible-proxmox/commit/f82b258f698f4fb4692060563ce364a517f9fd35))
* **hardware_facts:** load the OpenTofu inventory before the hardware facts play ([#1188](https://github.com/dryvist/ansible-proxmox/issues/1188)) ([73a3501](https://github.com/dryvist/ansible-proxmox/commit/73a3501ecd5b474cf15b2d0efdbf360ef667c509))
* **idrac_power:** pass the BMC password to ipmitool through the environment ([#1170](https://github.com/dryvist/ansible-proxmox/issues/1170)) ([eb5ca12](https://github.com/dryvist/ansible-proxmox/commit/eb5ca12d20eeaa74a98c563ef6d58ff8c1cb719d))
* **inventory:** follow the object-store volume to bulk/object ([#1204](https://github.com/dryvist/ansible-proxmox/issues/1204)) ([c0bf704](https://github.com/dryvist/ansible-proxmox/commit/c0bf704b424e0e01b9c8b97f52524947536b5830))
* **local_identities:** drop the BMC network read from the diagnostics allowlist ([#1182](https://github.com/dryvist/ansible-proxmox/issues/1182)) ([4a2e875](https://github.com/dryvist/ansible-proxmox/commit/4a2e8756497b35d639a3f610dc5a03e5b1823fa0))
* pin Ansible dependencies and track Molecule images ([52b790c](https://github.com/dryvist/ansible-proxmox/commit/52b790c8a09d54796e9179566ec3e84b1dd6abf7))
* **proxmox_monitoring:** add capacity hysteresis ([#1171](https://github.com/dryvist/ansible-proxmox/issues/1171)) ([1443d24](https://github.com/dryvist/ansible-proxmox/commit/1443d249e577c32421e133212fc9e902f4413282))
* **pve_backup_jobs:** create the PBS storage disabled and enable it after the password file ([#1197](https://github.com/dryvist/ansible-proxmox/issues/1197)) ([b6de4dc](https://github.com/dryvist/ansible-proxmox/commit/b6de4dc5c3df6bf5161dc40267f9d30ae4519221))
* **pve_backup_jobs:** create the PVE storage secrets directory before the password write ([#1198](https://github.com/dryvist/ansible-proxmox/issues/1198)) ([2bd25d8](https://github.com/dryvist/ansible-proxmox/commit/2bd25d8a4b203417ace3cc93837cf22451511541))
* **pve_backup_jobs:** define the PBS storage with pvesh and the PVE password file ([#1196](https://github.com/dryvist/ansible-proxmox/issues/1196)) ([b2a48fb](https://github.com/dryvist/ansible-proxmox/commit/b2a48fb214afd53ccdd0a42094cab3402120c2ab))
* **pve_backup_jobs:** disable the guests-pve-w5900 backup job ([#1202](https://github.com/dryvist/ansible-proxmox/issues/1202)) ([7d1cdb7](https://github.com/dryvist/ansible-proxmox/commit/7d1cdb7160d824511f788cc1e8f39c00601c2107))
* **pve_backup_jobs:** install python3-proxmoxer before the storage module runs ([#1194](https://github.com/dryvist/ansible-proxmox/issues/1194)) ([35750d5](https://github.com/dryvist/ansible-proxmox/commit/35750d5dcd909baecf9395ebfbfd5e494457670c))
* **pve_backup_jobs:** reconcile the PBS storage through the PVE API without proxmoxer ([#1195](https://github.com/dryvist/ansible-proxmox/issues/1195)) ([fcdbd02](https://github.com/dryvist/ansible-proxmox/commit/fcdbd02b0103262dcf0db6170e94b7f57e541d76))
* **pve_backup_jobs:** write the PBS password file in place on pmxcfs ([#1199](https://github.com/dryvist/ansible-proxmox/issues/1199)) ([0e96ad0](https://github.com/dryvist/ansible-proxmox/commit/0e96ad0499715fd907ad655269868e27104bff91))
* **pve_backup_jobs:** write the PBS password file with dd from stdin on pmxcfs ([#1200](https://github.com/dryvist/ansible-proxmox/issues/1200)) ([d2766e6](https://github.com/dryvist/ansible-proxmox/commit/d2766e605e5628a699bc4e37bdf2b6faabc0038c))
* refresh workflow dependencies from requirements.yml ([dcd3d63](https://github.com/dryvist/ansible-proxmox/commit/dcd3d6315834cd38dd9b8275a820cdf04c459e1e))
* **sanoid:** snapshot every storage-node guest disk and pull its rpool/data ([#1212](https://github.com/dryvist/ansible-proxmox/issues/1212)) ([692347a](https://github.com/dryvist/ansible-proxmox/commit/692347a426d47b61de7732e44f11103153495126))
* scrub bulk-nobackup off-peak and use current storage names in docs ([#1205](https://github.com/dryvist/ansible-proxmox/issues/1205)) ([f82e42b](https://github.com/dryvist/ansible-proxmox/commit/f82e42bc1560d36543d28c84c53009169daf8843))
* **ssh_ca_trust:** resolve the VM host-certificate name with regex_findall ([#1179](https://github.com/dryvist/ansible-proxmox/issues/1179)) ([7f8e140](https://github.com/dryvist/ansible-proxmox/commit/7f8e1401d3e86b5967cdd6f8f0d2ba4f336df67c))
* track Git dependency releases in Renovate ([#1173](https://github.com/dryvist/ansible-proxmox/issues/1173)) ([dc5524f](https://github.com/dryvist/ansible-proxmox/commit/dc5524f6abca2fa170e1920e9e99bd01cd285304))
* track pinned Ansible dependencies and Molecule images ([#1174](https://github.com/dryvist/ansible-proxmox/issues/1174)) ([52b790c](https://github.com/dryvist/ansible-proxmox/commit/52b790c8a09d54796e9179566ec3e84b1dd6abf7))
* use the shared Molecule workflow ([660fc3e](https://github.com/dryvist/ansible-proxmox/commit/660fc3e0522a3099987579c8609d62b282e2231e))

## [2.36.0](https://github.com/dryvist/ansible-proxmox/compare/v2.35.0...v2.36.0) (2026-10-21)


### Features

* reconcile iDRAC6 console account access ([#1167](https://github.com/dryvist/ansible-proxmox/issues/1167)) ([fd10db0](https://github.com/dryvist/ansible-proxmox/commit/fd10db06a6f3b9cfec202ae760615d70484473ac))

## [2.35.0](https://github.com/dryvist/ansible-proxmox/compare/v2.34.0...v2.35.0) (2026-10-20)


### Features

* **lxc_storage_mount_sizes:** attach declared storage mounts missing from the guest ([#1160](https://github.com/dryvist/ansible-proxmox/issues/1160)) ([5bb279a](https://github.com/dryvist/ansible-proxmox/commit/5bb279aefcd8973244dd5aa4df9f0c7ae6ab75ef))


### Bug Fixes

* guard check-mode archive and NVIDIA unit checks ([#1163](https://github.com/dryvist/ansible-proxmox/issues/1163)) ([e2a7099](https://github.com/dryvist/ansible-proxmox/commit/e2a7099c559e7368fd1c634f0a93b2b5c4341929))

## [2.34.0](https://github.com/dryvist/ansible-proxmox/compare/v2.33.2...v2.34.0) (2026-10-20)


### Features

* **pve-ha:** add per-job replication enablement ([#1161](https://github.com/dryvist/ansible-proxmox/issues/1161)) ([9e17ad8](https://github.com/dryvist/ansible-proxmox/commit/9e17ad8c3044350b2e20120d5acb05b3100113a9))
* **pve-ha:** support per-job replication enablement ([9e17ad8](https://github.com/dryvist/ansible-proxmox/commit/9e17ad8c3044350b2e20120d5acb05b3100113a9))


### Bug Fixes

* make role check-mode previews skip unavailable work ([#1158](https://github.com/dryvist/ansible-proxmox/issues/1158)) ([2afca13](https://github.com/dryvist/ansible-proxmox/commit/2afca1344fda9d769bf3ddc9bba8f9792527b8d4))

## [2.33.2](https://github.com/dryvist/ansible-proxmox/compare/v2.33.1...v2.33.2) (2026-10-20)


### Bug Fixes

* **lxc_storage_mount_sizes:** read storage availability in bytes ([#1156](https://github.com/dryvist/ansible-proxmox/issues/1156)) ([c55b302](https://github.com/dryvist/ansible-proxmox/commit/c55b302b0065f9adefe88d844107640b100aa62c))

## [2.33.1](https://github.com/dryvist/ansible-proxmox/compare/v2.33.0...v2.33.1) (2026-10-20)


### Bug Fixes

* **inventory:** use proxmox_node_name for SSH fallback ([#1153](https://github.com/dryvist/ansible-proxmox/issues/1153)) ([5af053c](https://github.com/dryvist/ansible-proxmox/commit/5af053cedc1012c7709678fa0d07cab494894960))

## [2.33.0](https://github.com/dryvist/ansible-proxmox/compare/v2.32.4...v2.33.0) (2026-10-20)


### Features

* **lxc:** reconcile storage mount sizes ([#1143](https://github.com/dryvist/ansible-proxmox/issues/1143)) ([9fceb36](https://github.com/dryvist/ansible-proxmox/commit/9fceb365e2fce537cd4cb539a1862056482a5fc4))

## [2.32.4](https://github.com/dryvist/ansible-proxmox/compare/v2.32.3...v2.32.4) (2026-10-20)


### Bug Fixes

* **fan_control:** keep read tasks active in check mode ([#1145](https://github.com/dryvist/ansible-proxmox/issues/1145)) ([e884947](https://github.com/dryvist/ansible-proxmox/commit/e884947432cac57c1ac8bf0c5127928afa3de7fd))
* **zfs_pools:** resolve root filesystem before reserving headroom ([#1144](https://github.com/dryvist/ansible-proxmox/issues/1144)) ([ca8f372](https://github.com/dryvist/ansible-proxmox/commit/ca8f3722cc66bf6d6a085ca04be1e5bd2a2e7a35))

## [2.32.3](https://github.com/dryvist/ansible-proxmox/compare/v2.32.2...v2.32.3) (2026-10-20)


### Bug Fixes

* **guest_power:** verify node-wide guest states ([#1141](https://github.com/dryvist/ansible-proxmox/issues/1141)) ([619c981](https://github.com/dryvist/ansible-proxmox/commit/619c981e38c8bb5b8a265c9ad6797d6570151d2e))
* **pve_ha:** list cloud-init cleanup candidates through the storage content API ([#1140](https://github.com/dryvist/ansible-proxmox/issues/1140)) ([b6a57a9](https://github.com/dryvist/ansible-proxmox/commit/b6a57a98e025c237d1a25cf011beaa95d30a0845))

## [2.32.2](https://github.com/dryvist/ansible-proxmox/compare/v2.32.1...v2.32.2) (2026-10-20)


### Bug Fixes

* **pve_ha:** clean orphaned cloud-init volumes ([#1135](https://github.com/dryvist/ansible-proxmox/issues/1135)) ([2e479cb](https://github.com/dryvist/ansible-proxmox/commit/2e479cba9bd4b63631683edef4d13d24e956048a))

## [2.32.1](https://github.com/dryvist/ansible-proxmox/compare/v2.32.0...v2.32.1) (2026-10-20)


### Bug Fixes

* **pve_syslog_forwarder:** bound task log input work ([#1133](https://github.com/dryvist/ansible-proxmox/issues/1133)) ([98be30f](https://github.com/dryvist/ansible-proxmox/commit/98be30f1f8300e860ebbe10f87e935529ae558ce))

## [2.32.0](https://github.com/dryvist/ansible-proxmox/compare/v2.31.0...v2.32.0) (2026-10-20)


### Features

* **pve-syslog-forwarder:** collect Proxmox task logs ([#1129](https://github.com/dryvist/ansible-proxmox/issues/1129)) ([4d08a64](https://github.com/dryvist/ansible-proxmox/commit/4d08a640e71e7f7387378bfcea84b747ee422164))

## [2.31.0](https://github.com/dryvist/ansible-proxmox/compare/v2.30.0...v2.31.0) (2026-10-20)


### Features

* declare storage headroom and log retention ([#1122](https://github.com/dryvist/ansible-proxmox/issues/1122)) ([911bf25](https://github.com/dryvist/ansible-proxmox/commit/911bf25725bd2580bf4aa2c940467aec52d025cb))
* node-wide guest start and stop, and pve_ha ignored resources ([#1119](https://github.com/dryvist/ansible-proxmox/issues/1119)) ([b8e944c](https://github.com/dryvist/ansible-proxmox/commit/b8e944c754bbcc8d4935c585f5c8ab14d8140f91))


### Bug Fixes

* **pve_ha:** read replicated container configs on their live node ([#1121](https://github.com/dryvist/ansible-proxmox/issues/1121)) ([3835fdf](https://github.com/dryvist/ansible-proxmox/commit/3835fdff95d11a3945b077cbfac238eb7c9c76b0))

## [2.30.0](https://github.com/dryvist/ansible-proxmox/compare/v2.29.1...v2.30.0) (2026-10-20)


### Features

* **pve_ha:** suspend replication jobs by target node ([#1116](https://github.com/dryvist/ansible-proxmox/issues/1116)) ([5176c8c](https://github.com/dryvist/ansible-proxmox/commit/5176c8c8dc9fc9add022c071205f342f2f1def7d))


### Bug Fixes

* **deps:** require amazon.aws 11.3.0 without deprecated text imports ([#1115](https://github.com/dryvist/ansible-proxmox/issues/1115)) ([e0da0bc](https://github.com/dryvist/ansible-proxmox/commit/e0da0bc8b052d8ef342fe814da687d8a0c92add4))
* **inventory:** set the hung-task threshold for every rack server ([#1118](https://github.com/dryvist/ansible-proxmox/issues/1118)) ([0755a56](https://github.com/dryvist/ansible-proxmox/commit/0755a569a5124d8e37754b4e8c5a5faba9acfdb7))

## [2.29.1](https://github.com/dryvist/ansible-proxmox/compare/v2.29.0...v2.29.1) (2026-10-20)


### Bug Fixes

* include localhost in effective Ansible limits ([#1110](https://github.com/dryvist/ansible-proxmox/issues/1110)) ([cbcdc5b](https://github.com/dryvist/ansible-proxmox/commit/cbcdc5befa7f1d6d5c6a27bfd16959736f0c35c1))

## [2.29.0](https://github.com/dryvist/ansible-proxmox/compare/v2.28.2...v2.29.0) (2026-10-20)


### Features

* **idrac_power:** report chassis faults and recent BMC events on status runs ([#1107](https://github.com/dryvist/ansible-proxmox/issues/1107)) ([48c892d](https://github.com/dryvist/ansible-proxmox/commit/48c892d77b2245d489c12f284556b1b25c5b58ad))
* **idrac_power:** report chassis state and fail on soft-off timeout ([#1106](https://github.com/dryvist/ansible-proxmox/issues/1106)) ([a2fd4ac](https://github.com/dryvist/ansible-proxmox/commit/a2fd4aca55664f7d85c9691a2a9dde2e19442649))


### Bug Fixes

* **syncoid:** remove the replica job for a retired guest ([#1104](https://github.com/dryvist/ansible-proxmox/issues/1104)) ([1689d13](https://github.com/dryvist/ansible-proxmox/commit/1689d13fe48e0fdd3dec3174cc41f47179905cc6))

## [2.28.2](https://github.com/dryvist/ansible-proxmox/compare/v2.28.1...v2.28.2) (2026-10-19)


### Bug Fixes

* **ssh-ca-trust:** compare the effective allowed users as a set ([#1103](https://github.com/dryvist/ansible-proxmox/issues/1103)) ([ab4d835](https://github.com/dryvist/ansible-proxmox/commit/ab4d835d08913e064d9ffc9b4a740f69a13752ff))

## [2.28.1](https://github.com/dryvist/ansible-proxmox/compare/v2.28.0...v2.28.1) (2026-10-18)


### Bug Fixes

* **benchmark-client:** prefetch the serving-version vLLM image ([dec2a40](https://github.com/dryvist/ansible-proxmox/commit/dec2a404448adb8ae9e8e2841f6356dd29fff80b))
* **benchmark-client:** prefetch vLLM 0.32 x86_64 image ([#1100](https://github.com/dryvist/ansible-proxmox/issues/1100)) ([d0cb7eb](https://github.com/dryvist/ansible-proxmox/commit/d0cb7eb816cfae8d272d77a9ca94eea342470451))

## [2.28.0](https://github.com/dryvist/ansible-proxmox/compare/v2.27.0...v2.28.0) (2026-10-18)


### Features

* **upgrade:** quorum-guarded monthly node upgrade ([#1094](https://github.com/dryvist/ansible-proxmox/issues/1094)) ([06d89ad](https://github.com/dryvist/ansible-proxmox/commit/06d89adbfe5f1c4999c177fb8b0405d134f4d592))

## [2.27.0](https://github.com/dryvist/ansible-proxmox/compare/v2.26.0...v2.27.0) (2026-10-18)


### Features

* add parameterized guest recovery playbook ([#1079](https://github.com/dryvist/ansible-proxmox/issues/1079)) ([f3f4256](https://github.com/dryvist/ansible-proxmox/commit/f3f4256080a7c5a735d57e0b48bdd977b939807f))
* add scoped SSH access verification ([#1070](https://github.com/dryvist/ansible-proxmox/issues/1070)) ([f5dfd29](https://github.com/dryvist/ansible-proxmox/commit/f5dfd29eca696f1cbd8398ef56228e1d83627ce3))
* configure reusable fan modes ([#1069](https://github.com/dryvist/ansible-proxmox/issues/1069)) ([31ee9e9](https://github.com/dryvist/ansible-proxmox/commit/31ee9e99ce1e44fcd48620cabd972dd579c13d91))
* **fan-control:** add scoped publisher entry point ([#1074](https://github.com/dryvist/ansible-proxmox/issues/1074)) ([8216100](https://github.com/dryvist/ansible-proxmox/commit/8216100c12b4e1bdb6e41204fe1a308ba8083fce))
* **fan-control:** report mode-scoped maximum fan state ([#1072](https://github.com/dryvist/ansible-proxmox/issues/1072)) ([4ba500e](https://github.com/dryvist/ansible-proxmox/commit/4ba500edb59ede9bd3d3852e8b5d6b5d777e68bf))
* **nvidia_driver:** add GPU power-limit profiles ([#1082](https://github.com/dryvist/ansible-proxmox/issues/1082)) ([2bd6772](https://github.com/dryvist/ansible-proxmox/commit/2bd67728b4926e21d6082e62d49ceaa75757e046))
* **playbooks:** add benchmark client lifecycle automation ([#1080](https://github.com/dryvist/ansible-proxmox/issues/1080)) ([edee269](https://github.com/dryvist/ansible-proxmox/commit/edee269aa5ca102c4f8f343e9c2ab4846e08cc30))
* prepare Proxmox layers for benchmark blocks ([#1089](https://github.com/dryvist/ansible-proxmox/issues/1089)) ([cb855b5](https://github.com/dryvist/ansible-proxmox/commit/cb855b5d49efd00602f263eb5204e96f9438c312))


### Bug Fixes

* **benchmark-client:** call uv and Node by their installed paths ([#1086](https://github.com/dryvist/ansible-proxmox/issues/1086)) ([ef0a8da](https://github.com/dryvist/ansible-proxmox/commit/ef0a8daed97b0e5bccec865e8803271ffd8466f9))
* **benchmark-client:** compare only the uv version number ([#1087](https://github.com/dryvist/ansible-proxmox/issues/1087)) ([cd5d2b0](https://github.com/dryvist/ansible-proxmox/commit/cd5d2b08f33a7552ebcd60f6449849da0ae6c8d0))
* **benchmark-client:** install Docker CLI with the engine ([#1088](https://github.com/dryvist/ansible-proxmox/issues/1088)) ([f172b17](https://github.com/dryvist/ansible-proxmox/commit/f172b177b39a72b27ce61a5a9a3ad74f43212964))
* **benchmark-client:** normalize ownership tags before validation ([#1084](https://github.com/dryvist/ansible-proxmox/issues/1084)) ([9a0829c](https://github.com/dryvist/ansible-proxmox/commit/9a0829c130d8fa914b98d1b8879a4d76b6dbeb92))
* **benchmark-client:** verify the Node.js archive from its download directory ([#1085](https://github.com/dryvist/ansible-proxmox/issues/1085)) ([96c5b96](https://github.com/dryvist/ansible-proxmox/commit/96c5b96cb1c4115ee792290a234a6634a990d410))
* **fan-control:** persist selected mode at boot ([5cf1de8](https://github.com/dryvist/ansible-proxmox/commit/5cf1de87f42df772f67abf672582b4ad96058871))
* honor selected fan mode at boot ([#1071](https://github.com/dryvist/ansible-proxmox/issues/1071)) ([5cf1de8](https://github.com/dryvist/ansible-proxmox/commit/5cf1de87f42df772f67abf672582b4ad96058871))
* load Tofu inventory for benchmark client ([bdbb5fd](https://github.com/dryvist/ansible-proxmox/commit/bdbb5fd1b63cfa63b3617e4719c77017163d58d4))
* load Tofu inventory for benchmark clients ([#1083](https://github.com/dryvist/ansible-proxmox/issues/1083)) ([bdbb5fd](https://github.com/dryvist/ansible-proxmox/commit/bdbb5fd1b63cfa63b3617e4719c77017163d58d4))
* **pve_mssql_dump_retention:** run the retention live on the SQL Server host ([#1066](https://github.com/dryvist/ansible-proxmox/issues/1066)) ([d9ff8a8](https://github.com/dryvist/ansible-proxmox/commit/d9ff8a80076a2a143fb5163aaced0b7827dcd166))


### Performance

* **ci:** narrow Molecule selection and raise matrix concurrency ([#1081](https://github.com/dryvist/ansible-proxmox/issues/1081)) ([3e3444a](https://github.com/dryvist/ansible-proxmox/commit/3e3444a0cb28c7ce0b1939c1dd4cc2362c8c0f04))

## [2.26.0](https://github.com/dryvist/ansible-proxmox/compare/v2.25.0...v2.26.0) (2026-10-15)


### Features

* **pve_mssql_dump_retention:** archive then prune SQL Server dump directories ([#1062](https://github.com/dryvist/ansible-proxmox/issues/1062)) ([72a7ed8](https://github.com/dryvist/ansible-proxmox/commit/72a7ed8e224762b858ea550ee996141cfdf9b501))
* **sanoid:** add opt-in retention policy for syncoid replica targets ([#1061](https://github.com/dryvist/ansible-proxmox/issues/1061)) ([ad734fb](https://github.com/dryvist/ansible-proxmox/commit/ad734fb38687734725d7c3155f855a373b1959f7))


### Bug Fixes

* **pve_mssql_dump_retention:** read the mount table with findmnt ([5ff33d3](https://github.com/dryvist/ansible-proxmox/commit/5ff33d323e5bb86a4483ce86e572747bcce5e2d8))
* **pve_mssql_dump_retention:** read the mount table with findmnt ([#1065](https://github.com/dryvist/ansible-proxmox/issues/1065)) ([2cb123c](https://github.com/dryvist/ansible-proxmox/commit/2cb123c6d28fc45fbdcc33ac40853a748fc33730))
* **pve_mssql_dump_retention:** refresh mount facts before the mount assertion ([#1064](https://github.com/dryvist/ansible-proxmox/issues/1064)) ([b88b670](https://github.com/dryvist/ansible-proxmox/commit/b88b6707e3747b42e9d6cba04c9fa0eabf8616ae))

## [2.25.0](https://github.com/dryvist/ansible-proxmox/compare/v2.24.0...v2.25.0) (2026-10-14)


### Features

* **lxc_gpu_features:** allow one llm-gpu-classify container per node ([#1055](https://github.com/dryvist/ansible-proxmox/issues/1055)) ([b52bb74](https://github.com/dryvist/ansible-proxmox/commit/b52bb74e38f87a583264e2d25bfc1fdaa4622546))

## [2.24.0](https://github.com/dryvist/ansible-proxmox/compare/v2.23.0...v2.24.0) (2026-10-13)


### Features

* **pve_node_exporter:** collect SMART, NVMe and IPMI sensor metrics with the packaged collectors ([#1044](https://github.com/dryvist/ansible-proxmox/issues/1044)) ([8da6b6e](https://github.com/dryvist/ansible-proxmox/commit/8da6b6edc88fdda5ca1db5f80e99a7a1ac2f63d9))
* **pve_textfile_collectors:** add an HA state collector ([#1051](https://github.com/dryvist/ansible-proxmox/issues/1051)) ([136320c](https://github.com/dryvist/ansible-proxmox/commit/136320c7f0e955f146587fe879ea37728987009c))
* **pve_textfile_collectors:** add ZFS and Corosync textfile collectors ([#1048](https://github.com/dryvist/ansible-proxmox/issues/1048)) ([0c46916](https://github.com/dryvist/ansible-proxmox/commit/0c469161ccd56b12e74bbaa881d07d5bd7d8d257))


### Bug Fixes

* **lxc_gpu_features:** allow one serving and one llm-gpu-small gpu-passthrough guest per node ([#1045](https://github.com/dryvist/ansible-proxmox/issues/1045)) ([4bea217](https://github.com/dryvist/ansible-proxmox/commit/4bea217ce5a27950acf582d763e96072aa87e2cf))
* **lxc_gpu_features:** quote the running-state conditional of the restart handler ([#1046](https://github.com/dryvist/ansible-proxmox/issues/1046)) ([dd50581](https://github.com/dryvist/ansible-proxmox/commit/dd5058107c1b7cc7cbbde20cd189222a7039e4e6))
* **pve_node_exporter:** create the packaged collector directory before installing the packages ([#1049](https://github.com/dryvist/ansible-proxmox/issues/1049)) ([23115ac](https://github.com/dryvist/ansible-proxmox/commit/23115ac6c011a8f77e7b44653b99fc9540e35aa5))
* **ssh_ca_trust:** issue host certificates with lowercase principals ([#1050](https://github.com/dryvist/ansible-proxmox/issues/1050)) ([7e04b62](https://github.com/dryvist/ansible-proxmox/commit/7e04b62ca709a373507d9cf219f3d123c9b7314c))
* **zfs_scrub_window:** use a valid Documentation URI in the scrub units ([#1047](https://github.com/dryvist/ansible-proxmox/issues/1047)) ([74acedc](https://github.com/dryvist/ansible-proxmox/commit/74acedcef9a57514f188a2cd25374e604c9ccb0a))

## [2.23.0](https://github.com/dryvist/ansible-proxmox/compare/v2.22.0...v2.23.0) (2026-10-13)


### Features

* add the Nautobot pre-flight gate playbook ([#1039](https://github.com/dryvist/ansible-proxmox/issues/1039)) ([c4783ae](https://github.com/dryvist/ansible-proxmox/commit/c4783ae746127412b58fa6fc0e9df46617ca948d))
* **sanoid:** add a monthly-only template for rebuildable VMs ([86ec003](https://github.com/dryvist/ansible-proxmox/commit/86ec003d2810c6189fdec3d11c7d5827b733015b))
* **sanoid:** follow the Splunk VM across nodes ([5014f37](https://github.com/dryvist/ansible-proxmox/commit/5014f37cb3257eb25465d3b7fc73e296f3345d29))
* **sanoid:** follow the Splunk VM across nodes and add a monthly tier ([#1038](https://github.com/dryvist/ansible-proxmox/issues/1038)) ([f2a4e46](https://github.com/dryvist/ansible-proxmox/commit/f2a4e4638553677ba44d46225ab91d47141c8888))
* **zfs_scrub_window:** throttle scrub I/O through tmpfiles ([#1040](https://github.com/dryvist/ansible-proxmox/issues/1040)) ([0c24f9e](https://github.com/dryvist/ansible-proxmox/commit/0c24f9e4dc09dc307c549250495606b549520555))


### Bug Fixes

* **crash_diagnostics:** skip boot-partition memtest writes in check mode ([#1034](https://github.com/dryvist/ansible-proxmox/issues/1034)) ([967ec4b](https://github.com/dryvist/ansible-proxmox/commit/967ec4bfc6fc51e44aee58a75ba85e9ce148d4cb))
* **zfs_scrub_window:** keep the timers of declared pools ([#1041](https://github.com/dryvist/ansible-proxmox/issues/1041)) ([8a1f126](https://github.com/dryvist/ansible-proxmox/commit/8a1f1261f7af01a5757228454e110d94b1cb74c0))

## [2.22.0](https://github.com/dryvist/ansible-proxmox/compare/v2.21.0...v2.22.0) (2026-10-12)


### Features

* **crash_diagnostics:** configurable hung_task_timeout_secs ([#1017](https://github.com/dryvist/ansible-proxmox/issues/1017)) ([7012f84](https://github.com/dryvist/ansible-proxmox/commit/7012f847a40172ea2cea3689608c564f28c2bc8d))
* **crash_diagnostics:** configurable hung_task_timeout_secs, 600 s on one storage node ([7012f84](https://github.com/dryvist/ansible-proxmox/commit/7012f847a40172ea2cea3689608c564f28c2bc8d))
* **llm-model-store-seed:** exclude named containers from seeding ([#1024](https://github.com/dryvist/ansible-proxmox/issues/1024)) ([1906abf](https://github.com/dryvist/ansible-proxmox/commit/1906abfe763de56b44233e467087e11d73ee61a0))
* **pve_health_telemetry:** report the fullest zpool capacity ([#1026](https://github.com/dryvist/ansible-proxmox/issues/1026)) ([f6ad875](https://github.com/dryvist/ansible-proxmox/commit/f6ad875e40a376d962b68999ae05e7e66e4730a7))
* **pve-api-tokens:** mint a read-only token and cluster CA for nautobot ([51ac384](https://github.com/dryvist/ansible-proxmox/commit/51ac3844a8e2655cb808115df297a95e2336cfc6))
* **pve-api-tokens:** mint a read-only token and cluster CA for nautobot ([#1008](https://github.com/dryvist/ansible-proxmox/issues/1008)) ([fb3e694](https://github.com/dryvist/ansible-proxmox/commit/fb3e694cfd01462920bef7c6c8572e89b5aade6c))
* **zfs_scrub_window:** pause and resume ZFS scrubs on an off-peak schedule ([#1015](https://github.com/dryvist/ansible-proxmox/issues/1015)) ([75d5b17](https://github.com/dryvist/ansible-proxmox/commit/75d5b171bb4a1cb00108842e57f5e61dea462636))


### Bug Fixes

* **crash-diagnostics:** skip the sysctl read-back proof in check mode ([#1018](https://github.com/dryvist/ansible-proxmox/issues/1018)) ([950c0b4](https://github.com/dryvist/ansible-proxmox/commit/950c0b49bad2a3b80ac64c496af7cbdfe4d4e4ed))
* **guest-power:** read the end state back on the live node ([#1004](https://github.com/dryvist/ansible-proxmox/issues/1004)) ([9e6c104](https://github.com/dryvist/ansible-proxmox/commit/9e6c104901f61bb66d51881e8ff9e243bab09b23))
* **llm-model-store-seed:** read the pinned HuggingFace blob metadata in check mode ([#1022](https://github.com/dryvist/ansible-proxmox/issues/1022)) ([9d261ae](https://github.com/dryvist/ansible-proxmox/commit/9d261aee4cfdfbb88da7dda2165ef09f215c6518))
* **llm-model-store-seed:** run the volume path and config reads in check mode ([#1021](https://github.com/dryvist/ansible-proxmox/issues/1021)) ([d67fece](https://github.com/dryvist/ansible-proxmox/commit/d67fecef4bff0e137706eb19ff9199102218db08))
* **pve_notifications:** send title and message on the ntfy webhook ([#1020](https://github.com/dryvist/ansible-proxmox/issues/1020)) ([8a82a56](https://github.com/dryvist/ansible-proxmox/commit/8a82a56904f2d93d7734a9b5441f26fa766cce2b))
* **pve-ha:** drop the immovable declaration for a guest HA does not manage ([025bffa](https://github.com/dryvist/ansible-proxmox/commit/025bffa8b8eece6504e4bc17395858b73f69e719))
* **pve-ha:** drop the immovable declaration for a guest HA does not manage ([#1011](https://github.com/dryvist/ansible-proxmox/issues/1011)) ([5a007b0](https://github.com/dryvist/ansible-proxmox/commit/5a007b0aeb5eeca13d9aab175c1f081a7a3d3cb9))
* **pve-ha:** ignore HA resources that have no recovery node ([#1005](https://github.com/dryvist/ansible-proxmox/issues/1005)) ([0b9b57d](https://github.com/dryvist/ansible-proxmox/commit/0b9b57d15ee4eefc1d34e06fcd8b4ac53c453e5f))
* **pve-health-telemetry:** skip the journal read-back proof in check mode ([#1014](https://github.com/dryvist/ansible-proxmox/issues/1014)) ([5fe7eb3](https://github.com/dryvist/ansible-proxmox/commit/5fe7eb320fda912068682946323979244cc6dfd5))
* **pve-notifications:** read existing targets and matchers in check mode ([#1027](https://github.com/dryvist/ansible-proxmox/issues/1027)) ([e008a0c](https://github.com/dryvist/ansible-proxmox/commit/e008a0c277638e786cf47b85fbe3a31fb6ecfb37))
* run read-only OpenBao and pvesh reads in check mode ([#1019](https://github.com/dryvist/ansible-proxmox/issues/1019)) ([2241a02](https://github.com/dryvist/ansible-proxmox/commit/2241a0214d5126a766810ed60c1155e9ea28d788))
* **ssh-ca-trust:** preview host-cert installs in check mode ([#1025](https://github.com/dryvist/ansible-proxmox/issues/1025)) ([c02ebef](https://github.com/dryvist/ansible-proxmox/commit/c02ebef7aef218627a71c419470fef9a03b37111))
* **ssh-ca-trust:** run read-only probes in check mode ([#1023](https://github.com/dryvist/ansible-proxmox/issues/1023)) ([cb3fc07](https://github.com/dryvist/ansible-proxmox/commit/cb3fc071dc3159c26a217582db19c6820e9fa3cd))
* **wol-enable:** read link and NIC state in check mode ([#1028](https://github.com/dryvist/ansible-proxmox/issues/1028)) ([66aec9b](https://github.com/dryvist/ansible-proxmox/commit/66aec9b7684902f6937e542d6251ab2e9040f4d3))
* **zfs-pools:** refresh initramfs when zfs.conf changes ([#1006](https://github.com/dryvist/ansible-proxmox/issues/1006)) ([7692db7](https://github.com/dryvist/ansible-proxmox/commit/7692db72344c7ccd1605837e20a74cb09b2cee58))
* **zfs-pools:** treat a null nfs_export_permissions as not declared ([#1001](https://github.com/dryvist/ansible-proxmox/issues/1001)) ([2fb204f](https://github.com/dryvist/ansible-proxmox/commit/2fb204fb659e29e5f01df9e14b2e5a36f52f95d0))

## [2.21.0](https://github.com/dryvist/ansible-proxmox/compare/v2.20.1...v2.21.0) (2026-10-11)


### Features

* rename the Ada Lovelace GPU guest to llm-ada-lovelace-6X-16G ([e1e3cd1](https://github.com/dryvist/ansible-proxmox/commit/e1e3cd185f703f995168b9e5a7f0ac223335ee4e))
* rename the Ada Lovelace GPU guest to llm-ada-lovelace-6X-16G ([20117b6](https://github.com/dryvist/ansible-proxmox/commit/20117b65ff585550e0720ffcea55f67083b4d7c0))

## [2.20.1](https://github.com/dryvist/ansible-proxmox/compare/v2.20.0...v2.20.1) (2026-10-09)


### Bug Fixes

* **nvidia_driver:** lift the GPU power cap on the workstation node ([#969](https://github.com/dryvist/ansible-proxmox/issues/969)) ([568c94f](https://github.com/dryvist/ansible-proxmox/commit/568c94f9e985c6ef71b51efc18426df031cbfbfb))

## [2.20.0](https://github.com/dryvist/ansible-proxmox/compare/v2.19.0...v2.20.0) (2026-10-09)


### Features

* **guest-power:** add variable-driven guest power playbook ([#955](https://github.com/dryvist/ansible-proxmox/issues/955)) ([63e5bbd](https://github.com/dryvist/ansible-proxmox/commit/63e5bbd12c61ef88f8e30ed07a24ce9a144971c3))


### Bug Fixes

* **ci:** grant actions: read to daily run limit callers ([#954](https://github.com/dryvist/ansible-proxmox/issues/954)) ([5bcb65b](https://github.com/dryvist/ansible-proxmox/commit/5bcb65b65a59cf07b2a2abafbe2632400cf0e1d0))
* **guest-power:** load the tofu inventory user ([#957](https://github.com/dryvist/ansible-proxmox/issues/957)) ([f56f975](https://github.com/dryvist/ansible-proxmox/commit/f56f975fb94bffdaf98b46f55f5df314954854e8))
* **guest-power:** read placement with command and skip nodes that did not answer ([cf12b95](https://github.com/dryvist/ansible-proxmox/commit/cf12b95de89b2372348a472750789ca2f74626d3))
* **inventory:** never fall back to localhost for proxmox hosts ([3a3abd4](https://github.com/dryvist/ansible-proxmox/commit/3a3abd4f38a0def1dbb90a74d1e5249ac4afc8a3))
* **inventory:** never fall back to localhost for proxmox hosts ([e8d6c94](https://github.com/dryvist/ansible-proxmox/commit/e8d6c9492775ede079a271adfe4014314f87acc2))
* **placement:** read cluster placement without a pty ([c70be67](https://github.com/dryvist/ansible-proxmox/commit/c70be675a867faa83b0deeb388546f5f5c66adae))

## [2.19.0](https://github.com/dryvist/ansible-proxmox/compare/v2.18.0...v2.19.0) (2026-10-07)


### Features

* add opt-in full-system stress sequence ([#918](https://github.com/dryvist/ansible-proxmox/issues/918)) ([fd697c1](https://github.com/dryvist/ansible-proxmox/commit/fd697c10d690139c02df0eaecbc37b6607a1991e))
* **ansible:** manage GPU engine guest handoff ([19b9a84](https://github.com/dryvist/ansible-proxmox/commit/19b9a84370fe4721c6c2ca965ff6387caf9d0805))
* enable GPU telemetry by capability tag ([#933](https://github.com/dryvist/ansible-proxmox/issues/933)) ([09716c6](https://github.com/dryvist/ansible-proxmox/commit/09716c63c5de239a6c29e61ddd20f37568b7b68b))
* **nvidia_driver:** cap the 4080 node's GPU at 200 W ([#921](https://github.com/dryvist/ansible-proxmox/issues/921)) ([44b6751](https://github.com/dryvist/ansible-proxmox/commit/44b6751e8ee7d71dace26f9d39ca2fd33313d5ea))
* **nvidia_driver:** return the GPU to its default power limit when no cap is declared ([#917](https://github.com/dryvist/ansible-proxmox/issues/917)) ([7445582](https://github.com/dryvist/ansible-proxmox/commit/7445582203fb0cf2e2e122928da8977fae3305a9))
* **placement:** verify guest memory budgets ([b65b7db](https://github.com/dryvist/ansible-proxmox/commit/b65b7dbd111ee060700a8630112f25de41edab65))
* **placement:** verify live guest memory budgets ([b1019df](https://github.com/dryvist/ansible-proxmox/commit/b1019df1012e866baad628141e61e0953cb7dcda))
* **pve_full_system_stress:** allow selected stages ([#928](https://github.com/dryvist/ansible-proxmox/issues/928)) ([bf1f7e2](https://github.com/dryvist/ansible-proxmox/commit/bf1f7e27855b1417c5a5aa5ad9d0b23f01eb1077))


### Bug Fixes

* **ansible:** declare temporary GPU power cap ([#931](https://github.com/dryvist/ansible-proxmox/issues/931)) ([96feac4](https://github.com/dryvist/ansible-proxmox/commit/96feac4e7f73db5935f07303849346158f2b4d48))
* **ansible:** set temporary GPU power limit to 270 W ([aa032e8](https://github.com/dryvist/ansible-proxmox/commit/aa032e87907a9f7e0247631b116aef9b339ccd75))
* **ansible:** set temporary GPU power limit to 270 W ([52fd54e](https://github.com/dryvist/ansible-proxmox/commit/52fd54e84b1dab76657ae5fabbb22cf0d1c6d1e3))
* **ansible:** set temporary GPU power limit to 275 W ([#937](https://github.com/dryvist/ansible-proxmox/issues/937)) ([d29e704](https://github.com/dryvist/ansible-proxmox/commit/d29e704b97d771c1748e511f87866c6a405d541b))
* **ci:** pin merged shared workflow ([#944](https://github.com/dryvist/ansible-proxmox/issues/944)) ([6496a39](https://github.com/dryvist/ansible-proxmox/commit/6496a3973cdc25b6cf592eeb6cee773696f1daa5))
* **ci:** scope molecule matrix and gate results ([6058e3e](https://github.com/dryvist/ansible-proxmox/commit/6058e3ec840effb79b347ba2ad2b6539c2b15580))
* **cribl_edge:** pin homelab-contracts with the in-role Edge restart ([c2c1961](https://github.com/dryvist/ansible-proxmox/commit/c2c1961814cc167c36aca186c038ce33275be551))
* **cribl_edge:** pin homelab-contracts with the in-role Edge restart ([59a98d7](https://github.com/dryvist/ansible-proxmox/commit/59a98d729d91030037d58be8447d8bf3ec148fe0))
* **gpu:** resolve passthrough and stress targets from tags ([e56cc2c](https://github.com/dryvist/ansible-proxmox/commit/e56cc2c567bb212b6052d1bb274edbbc8c0715d4))
* **ha:** admit relocation before cluster writes ([#936](https://github.com/dryvist/ansible-proxmox/issues/936)) ([c0b28d3](https://github.com/dryvist/ansible-proxmox/commit/c0b28d377d6ef55cc743507ba0307d3b7f44ad9b))
* **inventory:** reject unresolved nesting capability targets ([2b1d832](https://github.com/dryvist/ansible-proxmox/commit/2b1d8322d3c1004a3aa09e3a7dd3a615d89bd084))
* keep full-system stress guards active for long runs ([#920](https://github.com/dryvist/ansible-proxmox/issues/920)) ([4c22e2e](https://github.com/dryvist/ansible-proxmox/commit/4c22e2e5569449d129bbef9e6087c3bc0807da34))
* **kernel_tuning:** render the CPU governor entry from a template ([2bf8d0d](https://github.com/dryvist/ansible-proxmox/commit/2bf8d0d1a8af6177786c4f4b1c5c2e04513ff73a))
* **kernel_tuning:** render the CPU governor entry from a template ([7fa9051](https://github.com/dryvist/ansible-proxmox/commit/7fa9051bbc12f08a442623097290f740531d36d1))
* **kernel_tuning:** write the CPU governor entry without ansible_managed ([5032e10](https://github.com/dryvist/ansible-proxmox/commit/5032e104d1b3d772099c8fbcef18da5b8fa6c823))
* **proxy:** consume shared cache URLs from inventory ([3d34fd5](https://github.com/dryvist/ansible-proxmox/commit/3d34fd5cc843015a1041b6a624ae8059fb6e1d53))
* **proxy:** read APT cache URLs from published inventory ([1b8c174](https://github.com/dryvist/ansible-proxmox/commit/1b8c174df4462a7414d59475b537fee08c17adb4))
* **pve_full_system_stress:** gate EDAC checks by ECC capability ([#922](https://github.com/dryvist/ansible-proxmox/issues/922)) ([50bd640](https://github.com/dryvist/ansible-proxmox/commit/50bd64076c7a1fd33a6f55259c41c6871e9d5bfb))
* **pve-full-system-stress:** derive GPU limit from T.Limit headroom ([#927](https://github.com/dryvist/ansible-proxmox/issues/927)) ([9c78071](https://github.com/dryvist/ansible-proxmox/commit/9c78071a43b6b56d71c76a8f060ec6b49b2fd0b5))
* **pve-full-system-stress:** read NVMe temperature from JSON smart-log ([#923](https://github.com/dryvist/ansible-proxmox/issues/923)) ([8f0030f](https://github.com/dryvist/ansible-proxmox/commit/8f0030f79a48cfbdc9bea3843a5b823608886b89))

## [2.18.0](https://github.com/dryvist/ansible-proxmox/compare/v2.17.0...v2.18.0) (2026-10-07)


### Features

* **ansible-proxmox:** add optional nvbandwidth utility ([#891](https://github.com/dryvist/ansible-proxmox/issues/891)) ([3cf6243](https://github.com/dryvist/ansible-proxmox/commit/3cf62435b6ce447fd8c51b2eba0ca8dc4c5ffe44))
* **ansible-proxmox:** consume node-declared NFS mounts ([#878](https://github.com/dryvist/ansible-proxmox/issues/878)) ([fd591df](https://github.com/dryvist/ansible-proxmox/commit/fd591dfe127c6275337526da3075ac501b5665c1))
* **ansible-proxmox:** support root-squashed NFS export permissions ([#896](https://github.com/dryvist/ansible-proxmox/issues/896)) ([fa137e2](https://github.com/dryvist/ansible-proxmox/commit/fa137e211b22c61558f397385a6c11907cd9f59a))
* **ansible:** add opt-in host systemd unit contracts ([5aff0b9](https://github.com/dryvist/ansible-proxmox/commit/5aff0b990e07b937512921662d8c1c34af479440))
* **ansible:** support unit virtualenv packages ([#893](https://github.com/dryvist/ansible-proxmox/issues/893)) ([841028b](https://github.com/dryvist/ansible-proxmox/commit/841028b703bd49614f2c02560458c85247db1937))
* **cribl_edge:** enable GPU metrics from NVIDIA opt-in ([#888](https://github.com/dryvist/ansible-proxmox/issues/888)) ([99eb062](https://github.com/dryvist/ansible-proxmox/commit/99eb06264f331588dedc418fb3f0c832ca890be9))
* **cribl:** enable detailed GPU metrics on the GPU node ([2335eb8](https://github.com/dryvist/ansible-proxmox/commit/2335eb8e28a6d45e3904153e986e4f4f5cc33e37))
* **cribl:** enable detailed GPU metrics on the GPU node ([1d41ed9](https://github.com/dryvist/ansible-proxmox/commit/1d41ed975ecd6647cb7274e966cc83d321c3dc02))
* **cribl:** scrape hardware sensors on the GPU node ([5164997](https://github.com/dryvist/ansible-proxmox/commit/51649974d70bd81481f007f3d11b85b0bb879dac))
* **cribl:** scrape hardware sensors on the GPU node ([2d48343](https://github.com/dryvist/ansible-proxmox/commit/2d48343ab4b03dae2ff7a4c511d0ded8217790d8))
* filter model store seeds from the shared catalog ([#872](https://github.com/dryvist/ansible-proxmox/issues/872)) ([2283759](https://github.com/dryvist/ansible-proxmox/commit/2283759b850154a7a29a5f361b91c152c7b817dc))
* **kernel_tuning:** declare CPU governor, performance on the GPU node ([1b860e6](https://github.com/dryvist/ansible-proxmox/commit/1b860e6bdbddb019117c577dcd311cc320c97973))
* **kernel_tuning:** declare CPU governor, set performance on the GPU node ([ac0d79b](https://github.com/dryvist/ansible-proxmox/commit/ac0d79be37a8072b85a1b9d71e7c57ed3897497a))
* **lxc_gpu_features:** bind NVIDIA devices into the llm-6000 guest ([#897](https://github.com/dryvist/ansible-proxmox/issues/897)) ([2e4a776](https://github.com/dryvist/ansible-proxmox/commit/2e4a776f0c1d7588666619920e770aa5597218fb))
* **network:** pin host uplinks to MAC addresses ([db6dceb](https://github.com/dryvist/ansible-proxmox/commit/db6dceb3cc1ab8ec5252a6a27bf986f85f3fe8ab))
* **network:** pin host uplinks to MAC addresses ([cd2b621](https://github.com/dryvist/ansible-proxmox/commit/cd2b621f9ed814f7ed38485cc74b26c8987f0cda))
* **nvidia_driver:** pin nvidia-open, add boot-time power cap, enable on pve-w1700 ([#876](https://github.com/dryvist/ansible-proxmox/issues/876)) ([38899db](https://github.com/dryvist/ansible-proxmox/commit/38899db7ff958c9ef669929987d5854a33d087cc))
* **nvidia:** set the GPU power limit to 250 W ([#881](https://github.com/dryvist/ansible-proxmox/issues/881)) ([5bc09aa](https://github.com/dryvist/ansible-proxmox/commit/5bc09aaeae7d5f4ca558c9f6508bb9808e817d23))
* **pve-w5900:** declare bridge uplink and optional GPU stress tooling ([#879](https://github.com/dryvist/ansible-proxmox/issues/879)) ([73fca73](https://github.com/dryvist/ansible-proxmox/commit/73fca7323f3174ab0b1aa95d3764aa653e99a1ee))
* **pve-w5900:** run the GPU at the driver's maximum board power ([#908](https://github.com/dryvist/ansible-proxmox/issues/908)) ([e3511a3](https://github.com/dryvist/ansible-proxmox/commit/e3511a3e1cf41140d93d94d80f1352a69207aa8f))
* **ssh_ca_trust:** issue host certificates to nodes and containers ([#901](https://github.com/dryvist/ansible-proxmox/issues/901)) ([94cf4e4](https://github.com/dryvist/ansible-proxmox/commit/94cf4e4fde5362c67fff2c2924b3640e43335e32))


### Bug Fixes

* **cribl_edge:** tag the Cribl Edge play so it can converge on its own ([17b34d4](https://github.com/dryvist/ansible-proxmox/commit/17b34d449faeec48fe85ee69556ecf3dd3987c71))
* **cribl_edge:** tag the Cribl Edge play so it can converge on its own ([7c8f6ec](https://github.com/dryvist/ansible-proxmox/commit/7c8f6ece6fa5c08c3f557b898be3924d0312bffb))
* **network:** derive management settings during enforcement ([b70c122](https://github.com/dryvist/ansible-proxmox/commit/b70c122493bfce06a0fd247804b3a62669042a24))
* **nvidia_driver:** install pinned packages before driver dependencies ([#882](https://github.com/dryvist/ansible-proxmox/issues/882)) ([258eb98](https://github.com/dryvist/ansible-proxmox/commit/258eb9857da85bdfc110576ad085b841bfe7d181))
* **nvidia_driver:** match Proxmox kernel pin output ([ad77eb8](https://github.com/dryvist/ansible-proxmox/commit/ad77eb8121be9f7fed9268839106a84fefa0c674))
* **nvidia_driver:** pin the kernel and DKMS headers ([f2c15b1](https://github.com/dryvist/ansible-proxmox/commit/f2c15b196ed5f5a71f3bdb03df71e2461bdf4884))
* **nvidia_driver:** pin the supported kernel and headers ([d63a878](https://github.com/dryvist/ansible-proxmox/commit/d63a87815d255332378d2110413d0b8ed6672648))
* **nvidia_driver:** split kernel pairing tasks ([91a7096](https://github.com/dryvist/ansible-proxmox/commit/91a7096818c2d60502c10092f447a2bd52883fba))
* **pve-ha:** reconcile declared replication jobs ([108b221](https://github.com/dryvist/ansible-proxmox/commit/108b221574b306987c8162820095d32f76f22b6a))
* **ssh_ca_trust:** parse container probe output in the host-cert decision ([#903](https://github.com/dryvist/ansible-proxmox/issues/903)) ([b1a9fad](https://github.com/dryvist/ansible-proxmox/commit/b1a9fad87be67474c5c2792d6b4ac31977b0affa))
* **wol_enable:** resolve pinned NICs by MAC ([248eb9d](https://github.com/dryvist/ansible-proxmox/commit/248eb9d18d8597355a4f8df45d39976e7f8e7613))
* **zfs_pools:** run read-only lookups in check mode ([#899](https://github.com/dryvist/ansible-proxmox/issues/899)) ([aea6379](https://github.com/dryvist/ansible-proxmox/commit/aea6379bf64637e94057c5b82f747749257f3a17))

## [2.17.0](https://github.com/dryvist/ansible-proxmox/compare/v2.16.0...v2.17.0) (2026-10-04)


### Features

* **pve-api-tokens:** publish optional consumer certificate ([#868](https://github.com/dryvist/ansible-proxmox/issues/868)) ([7bbdf79](https://github.com/dryvist/ansible-proxmox/commit/7bbdf790800d90d3d83f57808891fcf8d0e970e2))

## [2.16.0](https://github.com/dryvist/ansible-proxmox/compare/v2.15.0...v2.16.0) (2026-10-04)


### Features

* **pve_api_tokens:** mint read-only API tokens per consumer app ([#859](https://github.com/dryvist/ansible-proxmox/issues/859)) ([2b0645d](https://github.com/dryvist/ansible-proxmox/commit/2b0645d24234260acbb9f9f79578da7fb877bef2))


### Bug Fixes

* **llm_model_store_seed:** find the models mount anywhere in the mp value and remove surplus duplicates ([#861](https://github.com/dryvist/ansible-proxmox/issues/861)) ([a74d901](https://github.com/dryvist/ansible-proxmox/commit/a74d901aa3567839fa589fa4064a81c4fe89a5af))
* **llm_model_store_seed:** pass the new mount size to pct in GiB ([#858](https://github.com/dryvist/ansible-proxmox/issues/858)) ([3a0fb0b](https://github.com/dryvist/ansible-proxmox/commit/3a0fb0baf9e1a8ba63f69ac7b375565d103fdbc4))
* ssh_ca_trust, nas_storage and llm_model_store_seed converge fixes ([#857](https://github.com/dryvist/ansible-proxmox/issues/857)) ([b475917](https://github.com/dryvist/ansible-proxmox/commit/b4759176118229ea74d17b372a7043f081b104d2))

## [2.15.0](https://github.com/dryvist/ansible-proxmox/compare/v2.14.0...v2.15.0) (2026-10-03)


### Features

* **alerts:** publish zfs_fault_alert and pve_notifications through the ntfy hub ([#849](https://github.com/dryvist/ansible-proxmox/issues/849)) ([472d599](https://github.com/dryvist/ansible-proxmox/commit/472d599671a0da074d6fe0040585ea35b666f561))
* **hba_storcli:** auto-download perccli from pinned vendor archive ([#848](https://github.com/dryvist/ansible-proxmox/issues/848)) ([051ebc6](https://github.com/dryvist/ansible-proxmox/commit/051ebc66394f554ecefde878c032b44306711cd4))


### Bug Fixes

* **media_lxc_features:** bind-mount the seed dataset into download-vpn ([3b3d72f](https://github.com/dryvist/ansible-proxmox/commit/3b3d72f04f0f03d930457fe7412a9873ce421b08))
* **media_lxc_features:** bind-mount the seed dataset into download-vpn ([f92b7b9](https://github.com/dryvist/ansible-proxmox/commit/f92b7b954393fc27b9ff8991df274349df6667a9))

## [2.14.0](https://github.com/dryvist/ansible-proxmox/compare/v2.13.0...v2.14.0) (2026-10-02)


### Features

* **zfs_pools:** disable sync on docker-540's CI data disk ([#841](https://github.com/dryvist/ansible-proxmox/issues/841)) ([d081638](https://github.com/dryvist/ansible-proxmox/commit/d0816387ff43fe80924d6b198b5016db1853ebb9))


### Bug Fixes

* **cluster_ssh_trust:** exclude an unreachable peer instead of aborting the whole converge ([#842](https://github.com/dryvist/ansible-proxmox/issues/842)) ([10c8f71](https://github.com/dryvist/ansible-proxmox/commit/10c8f716fc4614f4cd259039e9c77cd27e1e533e))
* **pve_node_exporter:** correct the v1.12.1 release checksums ([#843](https://github.com/dryvist/ansible-proxmox/issues/843)) ([e0a98be](https://github.com/dryvist/ansible-proxmox/commit/e0a98befb73b82fb9eac48a9c73f605babe3ce6d))

## [2.13.0](https://github.com/dryvist/ansible-proxmox/compare/v2.12.0...v2.13.0) (2026-09-26)


### Features

* **kernel_tuning:** load hwmon sensor kernel modules fleet-wide ([#816](https://github.com/dryvist/ansible-proxmox/issues/816)) ([0375b35](https://github.com/dryvist/ansible-proxmox/commit/0375b3557dcc991a42f7c0fe6b4ad6d4d3eb5d58))
* **llm_model_store_seed:** seed llm fabric GGUFs from the storage-owning host ([#819](https://github.com/dryvist/ansible-proxmox/issues/819)) ([9932292](https://github.com/dryvist/ansible-proxmox/commit/99322928c75d72bee616563d0b123f2030a3e696))
* **nas_storage:** floor Samba protocol at SMB3 ([e9e348f](https://github.com/dryvist/ansible-proxmox/commit/e9e348f83aa5f78725a959b46016e698cb8ca57a))
* **nas_storage:** floor Samba protocol at SMB3 ([8299b91](https://github.com/dryvist/ansible-proxmox/commit/8299b91380df473cd48662e59b6871810783719a))
* **pve-w5900:** opt in to Cribl Edge GPU metrics ([#817](https://github.com/dryvist/ansible-proxmox/issues/817)) ([3754b6e](https://github.com/dryvist/ansible-proxmox/commit/3754b6e0628449ec8d065ff7bf9859ff4b9b6772))
* **ssh_ca_trust:** harden LXC sshd config to PVE-node parity ([#818](https://github.com/dryvist/ansible-proxmox/issues/818)) ([49ec0e1](https://github.com/dryvist/ansible-proxmox/commit/49ec0e1da2b137b944782a6901603eeba339078d))
* **ssh_ca_trust:** issue and install ssh host certificates ([#822](https://github.com/dryvist/ansible-proxmox/issues/822)) ([48dd02a](https://github.com/dryvist/ansible-proxmox/commit/48dd02af51e89e23cb74b471b5b7fb3355f410f6))


### Bug Fixes

* **requirements:** annotate the homelab-contracts git SHA pin for Renovate ([#820](https://github.com/dryvist/ansible-proxmox/issues/820)) ([61ed49c](https://github.com/dryvist/ansible-proxmox/commit/61ed49c3a802f4d4d150d43fcae167601b2bb746))
* **test:** stub ps in the backup identity test to stop reading the real host ([#824](https://github.com/dryvist/ansible-proxmox/issues/824)) ([8c79c0a](https://github.com/dryvist/ansible-proxmox/commit/8c79c0ac8ff15c6a961119a5f0cde5874ef1c56c))

## [2.12.0](https://github.com/dryvist/ansible-proxmox/compare/v2.11.1...v2.12.0) (2026-09-25)


### Features

* **pve_node_exporter:** enable drm collector for AMD GPU metrics ([#812](https://github.com/dryvist/ansible-proxmox/issues/812)) ([1c8dfe3](https://github.com/dryvist/ansible-proxmox/commit/1c8dfe3fba9a0af4f50fbcfec33bbba42cb2c91f))


### Bug Fixes

* **docker_lxc_features:** apply Docker LXC features to every docker-tagged container ([#811](https://github.com/dryvist/ansible-proxmox/issues/811)) ([d24f946](https://github.com/dryvist/ansible-proxmox/commit/d24f946d29aa64c566309740f8e77ff8505591b0))

## [2.11.1](https://github.com/dryvist/ansible-proxmox/compare/v2.11.0...v2.11.1) (2026-09-25)


### Bug Fixes

* **idrac_kiosk:** keep the chromium profile in the runtime directory ([#807](https://github.com/dryvist/ansible-proxmox/issues/807)) ([6ae3c3b](https://github.com/dryvist/ansible-proxmox/commit/6ae3c3b685cf1315f69d8db00f18cfd0bcdb9052))

## [2.11.0](https://github.com/dryvist/ansible-proxmox/compare/v2.10.0...v2.11.0) (2026-09-25)


### Features

* **idrac_kiosk:** configurable URL, emoji fonts, power key ignored while running ([#803](https://github.com/dryvist/ansible-proxmox/issues/803)) ([4b175c1](https://github.com/dryvist/ansible-proxmox/commit/4b175c131b1e9716340ab77c5423a9b54d5d0e78))

## [2.10.0](https://github.com/dryvist/ansible-proxmox/compare/v2.9.1...v2.10.0) (2026-09-24)


### Features

* **container_start:** start allowlisted containers with pct over SSH on their live node ([#797](https://github.com/dryvist/ansible-proxmox/issues/797)) ([daa3900](https://github.com/dryvist/ansible-proxmox/commit/daa3900f6562fe9cc9fc261dd4d68614c6ef2329))


### Bug Fixes

* **container_start:** run pct start and pct status through the command module ([#798](https://github.com/dryvist/ansible-proxmox/issues/798)) ([e539067](https://github.com/dryvist/ansible-proxmox/commit/e5390677774afecd929523b79a392f9c88c0aa0d))
* **crash_diagnostics:** forward systemd-pstore panic dumps to the journal ([#794](https://github.com/dryvist/ansible-proxmox/issues/794)) ([e580c04](https://github.com/dryvist/ansible-proxmox/commit/e580c04bc180e52feced0ee32ccfcf56cce2b0e5))
* **inventory,hba_storcli:** drop decommissioned node, scope perccli by hardware ([#790](https://github.com/dryvist/ansible-proxmox/issues/790)) ([3bfff9d](https://github.com/dryvist/ansible-proxmox/commit/3bfff9d6ce323b7235b3385d1b7e5e616e01077b))
* **pve_ha:** only reference HA-managed guests in anti-affinity rules ([#793](https://github.com/dryvist/ansible-proxmox/issues/793)) ([53445a9](https://github.com/dryvist/ansible-proxmox/commit/53445a9d8268a4d66dfb3e5ad5977209c0b0b00d))
* **pve_ha:** reconcile stale node-affinity membership across converges ([#795](https://github.com/dryvist/ansible-proxmox/issues/795)) ([4c87563](https://github.com/dryvist/ansible-proxmox/commit/4c875635fa1ba32abc91e51b4f5b0883f333351d))
* **pve_ha:** write shutdown_policy inside datacenter.cfg's ha property ([#796](https://github.com/dryvist/ansible-proxmox/issues/796)) ([d7927ea](https://github.com/dryvist/ansible-proxmox/commit/d7927ea658a5b65ef46b633e24817750c80aa468))
* **pve_notifications,zfs_fault_alert:** use PVE 9 notification API path, derive Zammad customer ([#791](https://github.com/dryvist/ansible-proxmox/issues/791)) ([3c1a3c5](https://github.com/dryvist/ansible-proxmox/commit/3c1a3c5dab2328bc242f37217e45ea4fcb99c3e0))
* **pve_notifications:** use lowercase HTTP method for the webhook endpoint ([#792](https://github.com/dryvist/ansible-proxmox/issues/792)) ([8590af4](https://github.com/dryvist/ansible-proxmox/commit/8590af446d6c0d3bd7782cfc653af204a22ced2e))

## [2.9.1](https://github.com/dryvist/ansible-proxmox/compare/v2.9.0...v2.9.1) (2026-09-21)


### Bug Fixes

* **cluster_ssh_trust:** correct pmxcfs guard, IP-based trust, and prove reachability ([#785](https://github.com/dryvist/ansible-proxmox/issues/785)) ([2256cb6](https://github.com/dryvist/ansible-proxmox/commit/2256cb6398b975969e1bb87937c542aefcee4217))
* **cluster_ssh_trust:** repair pmxcfs SSH symlinks when replaced by a plain file ([#784](https://github.com/dryvist/ansible-proxmox/issues/784)) ([b9000ee](https://github.com/dryvist/ansible-proxmox/commit/b9000ee66db43e5737f5d656d8e37702884165af))

## [2.9.0](https://github.com/dryvist/ansible-proxmox/compare/v2.8.2...v2.9.0) (2026-09-19)


### Features

* **pve_notifications:** route backup/HA/replication/update events to ntfy ([#775](https://github.com/dryvist/ansible-proxmox/issues/775)) ([e1307b6](https://github.com/dryvist/ansible-proxmox/commit/e1307b6021f8a3a4b5c11b2a2a2b0198026f2bf2))


### Bug Fixes

* **ci:** cache Galaxy collections in the Molecule workflow ([e57516d](https://github.com/dryvist/ansible-proxmox/commit/e57516d59ad1ea9bb2b4f977dcc5840b5fd3b7ba))
* **ci:** cache Galaxy collections in the Molecule workflow ([8fc9d7e](https://github.com/dryvist/ansible-proxmox/commit/8fc9d7e86409650b76fbd3cdbec637f7d9603802))
* **ci:** forward the router secrets to ai-pr-care with secrets: inherit ([27bc0b5](https://github.com/dryvist/ansible-proxmox/commit/27bc0b546d9026d18c16f0d6e67697f9e16269d9))
* **ci:** forward the router secrets to ai-pr-care with secrets: inherit ([adc5520](https://github.com/dryvist/ansible-proxmox/commit/adc5520fbef5ce379e5486b733a83452df95aadd))

## [2.8.2](https://github.com/dryvist/ansible-proxmox/compare/v2.8.1...v2.8.2) (2026-09-12)


### Bug Fixes

* **ssh_ca_trust:** trust the semaphore principal for root on LXC guests ([#771](https://github.com/dryvist/ansible-proxmox/issues/771)) ([2314f5a](https://github.com/dryvist/ansible-proxmox/commit/2314f5a89ab6c82b17bec796aee85b98f1fcd626))

## [2.8.1](https://github.com/dryvist/ansible-proxmox/compare/v2.8.0...v2.8.1) (2026-09-12)


### Bug Fixes

* **runner:** fall back to the ansible identity when semaphore login fails ([#766](https://github.com/dryvist/ansible-proxmox/issues/766)) ([19f767a](https://github.com/dryvist/ansible-proxmox/commit/19f767a573b7b897ab2cc4d60bbd1f42f1711048))
* **ssh_ca_trust:** render one principal and one CA key per line ([#765](https://github.com/dryvist/ansible-proxmox/issues/765)) ([575492d](https://github.com/dryvist/ansible-proxmox/commit/575492d616e95d862ebf7eebd716600e08e8a9fc))

## [2.8.0](https://github.com/dryvist/ansible-proxmox/compare/v2.7.1...v2.8.0) (2026-09-12)


### Features

* **runner:** authenticate as the execution plane's own identity when its credential is present ([cb7fa2c](https://github.com/dryvist/ansible-proxmox/commit/cb7fa2cade42fe76abd6e57a2f694324cd232ae0))
* **runner:** authenticate as the execution plane's own identity when its credential is present ([c9f4d5d](https://github.com/dryvist/ansible-proxmox/commit/c9f4d5d63b2fb492c9316c2229512ad3e2ec2935))

## [2.7.1](https://github.com/dryvist/ansible-proxmox/compare/v2.7.0...v2.7.1) (2026-09-11)


### Bug Fixes

* **inventory:** default ansible_user, which resolved to an empty string ([#756](https://github.com/dryvist/ansible-proxmox/issues/756)) ([20f01eb](https://github.com/dryvist/ansible-proxmox/commit/20f01ebf034580e163a8aea177fd27e9dbbff29d))
* **wol_enable:** correct the interface on one node, enrol the other ([#755](https://github.com/dryvist/ansible-proxmox/issues/755)) ([97c39bf](https://github.com/dryvist/ansible-proxmox/commit/97c39bfc9063ddefc8522a554e2dc6b954e00644))

## [2.7.0](https://github.com/dryvist/ansible-proxmox/compare/v2.6.0...v2.7.0) (2026-09-09)


### Features

* **placement:** fail when a guest is not on the node the inventory records ([#751](https://github.com/dryvist/ansible-proxmox/issues/751)) ([e0dc89d](https://github.com/dryvist/ansible-proxmox/commit/e0dc89dedf8d176800587e24f1599e203c7ccc90))

## [2.6.0](https://github.com/dryvist/ansible-proxmox/compare/v2.5.0...v2.6.0) (2026-09-09)


### Features

* **local_identities:** add a backup ingress service account ([#727](https://github.com/dryvist/ansible-proxmox/issues/727)) ([f89cafe](https://github.com/dryvist/ansible-proxmox/commit/f89cafeb5cac60ccacf336e6036d552e492e8dbc))
* **pve_ha,zfs_pools:** derive HA class, declare shutdown policy and pool import ([#742](https://github.com/dryvist/ansible-proxmox/issues/742)) ([bbd604b](https://github.com/dryvist/ansible-proxmox/commit/bbd604b5563410c538072acfb00caf25da8a859a))
* **pve_health_telemetry:** emit accumulated hardware-error totals ([#748](https://github.com/dryvist/ansible-proxmox/issues/748)) ([45e305a](https://github.com/dryvist/ansible-proxmox/commit/45e305a578c363d0a5b6ea9016daa0ef4cff2f8e))


### Bug Fixes

* **ntp:** step the clock and persist it to the RTC ([#747](https://github.com/dryvist/ansible-proxmox/issues/747)) ([95bb969](https://github.com/dryvist/ansible-proxmox/commit/95bb9698e666f26253a3b0595d9bf008205074e3))

## [2.5.0](https://github.com/dryvist/ansible-proxmox/compare/v2.4.0...v2.5.0) (2026-09-06)


### Features

* **docker_lxc_features:** cover the observability tier ([#739](https://github.com/dryvist/ansible-proxmox/issues/739)) ([05ed914](https://github.com/dryvist/ansible-proxmox/commit/05ed9147084d5e922a3da162990ca1243674fffe))
* **ssh-ca:** trust the semaphore principal for root certificate access ([#738](https://github.com/dryvist/ansible-proxmox/issues/738)) ([324382e](https://github.com/dryvist/ansible-proxmox/commit/324382e0ba87d33ea1057ad7a84598fd07573f62))

## [2.4.0](https://github.com/dryvist/ansible-proxmox/compare/v2.3.0...v2.4.0) (2026-09-03)


### Features

* **pve_backup_jobs:** PBS storage target and backup=1 on unflagged LXC data mounts ([#729](https://github.com/dryvist/ansible-proxmox/issues/729)) ([53a7694](https://github.com/dryvist/ansible-proxmox/commit/53a769454296864a23a67cdd6f677e15e5b95a5b))
* **pve_ha:** declare each guest's node-loss story and gate rules on storage ([#728](https://github.com/dryvist/ansible-proxmox/issues/728)) ([c9c4e30](https://github.com/dryvist/ansible-proxmox/commit/c9c4e3099600208e299091273d8993d51f352693))


### Bug Fixes

* **syncoid:** re-declare the frozen guest volumes and split the healthcheck ([#730](https://github.com/dryvist/ansible-proxmox/issues/730)) ([7b8c7af](https://github.com/dryvist/ansible-proxmox/commit/7b8c7afddf0e4df14944d7bdcbe8ecb8effd817f))

## [2.3.0](https://github.com/dryvist/ansible-proxmox/compare/v2.2.0...v2.3.0) (2026-09-02)


### Features

* **pve_ha:** per-guest replication targets and VM enrolment ([#722](https://github.com/dryvist/ansible-proxmox/issues/722)) ([8baa8f6](https://github.com/dryvist/ansible-proxmox/commit/8baa8f62a5f0eef91c790ed817fed08236b0b873))
* **sanoid:** snapshot the workstation backup dataset ([#723](https://github.com/dryvist/ansible-proxmox/issues/723)) ([26cf48e](https://github.com/dryvist/ansible-proxmox/commit/26cf48e05b0869e42cb5a64bff0ee7502566b560))

## [2.2.0](https://github.com/dryvist/ansible-proxmox/compare/v2.1.1...v2.2.0) (2026-08-28)


### Features

* **docker_lxc_features:** select dashboard guests too ([#717](https://github.com/dryvist/ansible-proxmox/issues/717)) ([0d873f1](https://github.com/dryvist/ansible-proxmox/commit/0d873f1df44b9a40b8ca01877f1bf044c46b58ab))

## [2.1.1](https://github.com/dryvist/ansible-proxmox/compare/v2.1.0...v2.1.1) (2026-08-27)


### Bug Fixes

* **ci:** retry the registry pull so a bad minute is not a failed role ([#712](https://github.com/dryvist/ansible-proxmox/issues/712)) ([a940b0d](https://github.com/dryvist/ansible-proxmox/commit/a940b0dff39053cebc8d5488d04a2520643f4784))

## [2.1.0](https://github.com/dryvist/ansible-proxmox/compare/v2.0.0...v2.1.0) (2026-08-27)


### Features

* **idrac_power:** converge the chassis power-restore policy on every BMC node ([#697](https://github.com/dryvist/ansible-proxmox/issues/697)) ([e6d18f0](https://github.com/dryvist/ansible-proxmox/commit/e6d18f07ab19d59b53a779125db00276b2dc9556))
* **pve_disk_inventory:** record which physical drive sits in which machine ([#699](https://github.com/dryvist/ansible-proxmox/issues/699)) ([9383679](https://github.com/dryvist/ansible-proxmox/commit/9383679c4f5b3544376346b7671e6a670ef8f6af))
* **pve_quorum_guard:** report corosync quorum headroom on every converge ([#698](https://github.com/dryvist/ansible-proxmox/issues/698)) ([d90b435](https://github.com/dryvist/ansible-proxmox/commit/d90b435b37fb57fd80f6e253d53b95ca43b41367))
* **wol_enable:** publish each node's wakeonlan key for pvenode wakeonlan ([#696](https://github.com/dryvist/ansible-proxmox/issues/696)) ([4e130b1](https://github.com/dryvist/ansible-proxmox/commit/4e130b12fb79bd74a6524d394303d6ec19d8bb11))
* **zfs_pools:** honour a declared sparse on pool-level storage too ([#702](https://github.com/dryvist/ansible-proxmox/issues/702)) ([fe9ecfb](https://github.com/dryvist/ansible-proxmox/commit/fe9ecfbe3473277b1da83d4e2a7ca19e33b7cd9e))
* **zfs_pools:** honour a declared sparse on Proxmox zfspool storage ([#701](https://github.com/dryvist/ansible-proxmox/issues/701)) ([6947c68](https://github.com/dryvist/ansible-proxmox/commit/6947c68d42a05c75227c2e85c6aa41ea1893fbc4))


### Bug Fixes

* **media_lxc_features:** give the ratio dataset the shared POSIX layer ([#708](https://github.com/dryvist/ansible-proxmox/issues/708)) ([3d771dd](https://github.com/dryvist/ansible-proxmox/commit/3d771dda8a94257e7c67c2db97883e903df63937))
* **postgres_standby:** falsy-aware default on pubkey debug render ([b761f1d](https://github.com/dryvist/ansible-proxmox/commit/b761f1d5578d1d422c175a05557985f5f832c613))
* **pve_disk_inventory:** refuse to write the artifact from a limited run ([#700](https://github.com/dryvist/ansible-proxmox/issues/700)) ([8c161b4](https://github.com/dryvist/ansible-proxmox/commit/8c161b42542e2b1e42084a90c709c20b77a553dd))
* **pve_ha:** pin every replica-less HA guest to its home node ([#707](https://github.com/dryvist/ansible-proxmox/issues/707)) ([f5a502c](https://github.com/dryvist/ansible-proxmox/commit/f5a502c2dee7d966d83fef72ea833022cfe5c756))
* **sanoid:** cover VM disks too, iterating the published list ([#705](https://github.com/dryvist/ansible-proxmox/issues/705)) ([6372eeb](https://github.com/dryvist/ansible-proxmox/commit/6372eeb6c384afcf516bf94143496cadbba35590))
* **sanoid:** derive Splunk's dataset roots from published state ([#706](https://github.com/dryvist/ansible-proxmox/issues/706)) ([63b51a4](https://github.com/dryvist/ansible-proxmox/commit/63b51a497d9c882098b1a17bd5821cc704d65713))
* **sanoid:** resolve a guest's dataset from its storage, never a literal pool ([#704](https://github.com/dryvist/ansible-proxmox/issues/704)) ([70cdbc0](https://github.com/dryvist/ansible-proxmox/commit/70cdbc0e7bb75ae7549e4a2964895ef2e4f7ac4b))

## [2.0.0](https://github.com/dryvist/ansible-proxmox/compare/v1.79.0...v2.0.0) (2026-08-22)


### ⚠ BREAKING CHANGES

* **nas_storage:** node_storage.<node>.smb.managed_users entries take `secret_prefix` in place of `name` and `password_secret_env`.

### Features


## [1.79.0](https://github.com/dryvist/ansible-proxmox/compare/v1.78.3...v1.79.0) (2026-08-22)


### Features

* **zfs:** wire pve-w5900 rpool fault signature directly to Zammad ([9093918](https://github.com/dryvist/ansible-proxmox/commit/909391811a8794678d8ddec25a3d6ebc7b782d60))


### Bug Fixes

* **cluster_ssh_trust:** assert at least one peer's host keys were scanned ([#686](https://github.com/dryvist/ansible-proxmox/issues/686)) ([70c7623](https://github.com/dryvist/ansible-proxmox/commit/70c76235b56b83cb8adc5420424a6d095821f007))
* **local_identities:** say so when an account has no way to authenticate ([#682](https://github.com/dryvist/ansible-proxmox/issues/682)) ([a5bfec3](https://github.com/dryvist/ansible-proxmox/commit/a5bfec383dace70e976bdba00963af60dfbd1956))

## [1.78.3](https://github.com/dryvist/ansible-proxmox/compare/v1.78.2...v1.78.3) (2026-08-22)


### Bug Fixes

* **inventory:** key node references by role instead of composing a name ([#677](https://github.com/dryvist/ansible-proxmox/issues/677)) ([72d9a6e](https://github.com/dryvist/ansible-proxmox/commit/72d9a6e954c56ea777fcfa3f13612476f2a41c2d))

## [1.78.2](https://github.com/dryvist/ansible-proxmox/compare/v1.78.1...v1.78.2) (2026-08-22)


### Bug Fixes

* **zfs_pools:** an undeclared topology is null, not absent ([f122b3f](https://github.com/dryvist/ansible-proxmox/commit/f122b3f23fbd13762e6ea09fd970e7f5ee848374))
* **zfs_pools:** treat an undeclared topology as absent rather than defined ([6a75ef5](https://github.com/dryvist/ansible-proxmox/commit/6a75ef5c8ff0c35a1bbbfb55ff82f66013046c9e))

## [1.78.1](https://github.com/dryvist/ansible-proxmox/compare/v1.78.0...v1.78.1) (2026-08-21)


### Bug Fixes

* **inventory:** key the R540 by its live node name so node_storage resolves ([#669](https://github.com/dryvist/ansible-proxmox/issues/669)) ([ac51f1e](https://github.com/dryvist/ansible-proxmox/commit/ac51f1e3fcef05b7185f3e59e0b230ed24980151))

## [1.78.0](https://github.com/dryvist/ansible-proxmox/compare/v1.77.0...v1.78.0) (2026-08-21)


### Features

* add git_mirror role for local repository backup ([#649](https://github.com/dryvist/ansible-proxmox/issues/649)) ([4ff594a](https://github.com/dryvist/ansible-proxmox/commit/4ff594ace6037ada9ec06f03718288973d5ad14a))
* **hba_storcli:** verify PERC-family controllers are true JBOD passthrough ([#664](https://github.com/dryvist/ansible-proxmox/issues/664)) ([9717784](https://github.com/dryvist/ansible-proxmox/commit/97177843aafc50bc042d39945148bba194728654))
* **local_identities:** add jevans (sudo) and admin (break-glass) accounts ([#665](https://github.com/dryvist/ansible-proxmox/issues/665)) ([1526412](https://github.com/dryvist/ansible-proxmox/commit/1526412e2c29e0a43dcaae091955bda82a44e901))
* **postgres_standby:** pull with a dedicated, pinned SSH identity ([2d100c7](https://github.com/dryvist/ansible-proxmox/commit/2d100c755d1eb709bc51b2439ab6c365c373ca59))
* **postgres_standby:** pull with a dedicated, pinned SSH identity ([a3eef92](https://github.com/dryvist/ansible-proxmox/commit/a3eef922ac53a8ca05d7575d9e8f79948f42d2ff))
* **zfs_pools:** manage ZFS module parameters and pool-level properties ([#661](https://github.com/dryvist/ansible-proxmox/issues/661)) ([81fd24b](https://github.com/dryvist/ansible-proxmox/commit/81fd24bc8a308b234421896b5cda55d767bb4fd7))


### Bug Fixes

* **molecule:** ensure rsync is available and match delete output portably ([5af935f](https://github.com/dryvist/ansible-proxmox/commit/5af935f6968e8ede6f8faf06ee2ce44ac22d09eb))
* **molecule:** give the prepare-less scenarios a Python-bearing image ([#638](https://github.com/dryvist/ansible-proxmox/issues/638)) ([a34b07f](https://github.com/dryvist/ansible-proxmox/commit/a34b07fc626315bdcf6555f3c8d0ae39f76834c0))
* **molecule:** give the remaining prepare-less scenario a Python-bearing image ([#648](https://github.com/dryvist/ansible-proxmox/issues/648)) ([dc10432](https://github.com/dryvist/ansible-proxmox/commit/dc1043288044d7d5bad37bf1bff6e6c089c49a5e))
* **molecule:** grant executable permissions to mock getfacl directory ([6c1be35](https://github.com/dryvist/ansible-proxmox/commit/6c1be35b9ac586f18050f64e8fe71f7837e86d45))
* **molecule:** make the nas_storage, node_scheduled_wake and evacuation scenarios runnable ([8da6ca2](https://github.com/dryvist/ansible-proxmox/commit/8da6ca2558a00b6d260e85ffc7469258149be862))
* **molecule:** make three scenarios runnable in CI ([14b93a9](https://github.com/dryvist/ansible-proxmox/commit/14b93a9f94d10e1ab124ea6ddb41280d0acac754))
* **molecule:** quote a membership operand and drop an unloadable assertion ([881e7aa](https://github.com/dryvist/ansible-proxmox/commit/881e7aa92ae4a4ed8d17d1144b990876c5f64cfb))
* **molecule:** render mock getfacl script via heredoc ([62ccf0d](https://github.com/dryvist/ansible-proxmox/commit/62ccf0d934c886f967b7da4589667cdbafe3c1eb))
* **molecule:** slurp rendered resume evidence across container connection ([7e54d5d](https://github.com/dryvist/ansible-proxmox/commit/7e54d5d229d3827ca269f129354aa45b8f1da75d))
* **molecule:** use /var/tmp for temporary verification artifacts ([2ea0669](https://github.com/dryvist/ansible-proxmox/commit/2ea066906317ee30610ecc8cdc8bb9b9cfb03935))
* **nas_storage:** safely navigate bao read attributes when skipped ([3401bb3](https://github.com/dryvist/ansible-proxmox/commit/3401bb3d857b9b586087a6b5f2e0293c2322bd8e))
* **pve_config_backup:** avoid the bash array-length Jinja comment trap ([a08d66a](https://github.com/dryvist/ansible-proxmox/commit/a08d66aa80620ec6876ab0ce0e233f57265a6da4))
* **pve_ha:** scope pve_ha_enabled correctly; drop postgres-apps from postgres-pair ([dee7d07](https://github.com/dryvist/ansible-proxmox/commit/dee7d07ac04c95b6b7b289ba8f19c63f53cac0d2))
* **zfs_pools,git_mirror,tests:** address review findings from the promotion PR ([#663](https://github.com/dryvist/ansible-proxmox/issues/663)) ([7a903e3](https://github.com/dryvist/ansible-proxmox/commit/7a903e394bae625ec31bb9082987584d72227a82))

## [1.77.0](https://github.com/dryvist/ansible-proxmox/compare/v1.76.0...v1.77.0) (2026-08-15)


### Features

* add pve_config_backup role for /etc/pve cluster config ([d660d18](https://github.com/dryvist/ansible-proxmox/commit/d660d18521b173f919a85b7832cc4dda9d6f524c))
* add sanoid snapshot policy for pve-w5900's OpenBao voters ([a1c2f87](https://github.com/dryvist/ansible-proxmox/commit/a1c2f87eead8839af293cdd4c6f770d6245096f8))
* **gpu:** bind NVIDIA device nodes into GPU containers ([#632](https://github.com/dryvist/ansible-proxmox/issues/632)) ([63eb3cc](https://github.com/dryvist/ansible-proxmox/commit/63eb3cccf521d055c1f414bd53d2bdc74a9eff22))
* **gpu:** install the NVIDIA host driver on the opted-in GPU node ([#626](https://github.com/dryvist/ansible-proxmox/issues/626)) ([fb7fc77](https://github.com/dryvist/ansible-proxmox/commit/fb7fc77d0d419f68e0d0d0e87cc32da2b9def858))
* **postgres_standby:** pull postgres-apps dumps off-node ([4bfc76c](https://github.com/dryvist/ansible-proxmox/commit/4bfc76c6b0558e870019fa0910c00801b13c1809))


### Bug Fixes

* **gpu:** create the NVIDIA Unified Memory device nodes at boot ([#629](https://github.com/dryvist/ansible-proxmox/issues/629)) ([c0acd37](https://github.com/dryvist/ansible-proxmox/commit/c0acd377042d91a2dbbf26cd1b63342b31c61c35))
* **gpu:** drop nvidia-smi from the driver package list -- it conflicts ([#628](https://github.com/dryvist/ansible-proxmox/issues/628)) ([6d947c4](https://github.com/dryvist/ansible-proxmox/commit/6d947c488b7fdcfe760b64d7a003c088a02a25c3))
* **gpu:** filter lspci on the vendor field instead of its rendered text ([#627](https://github.com/dryvist/ansible-proxmox/issues/627)) ([c74e92a](https://github.com/dryvist/ansible-proxmox/commit/c74e92ace14d00a0643d33abadd241046b445b56))
* **gpu:** quote the stat format so device enumeration returns paths ([#637](https://github.com/dryvist/ansible-proxmox/issues/637)) ([57958d6](https://github.com/dryvist/ansible-proxmox/commit/57958d61b71b59ed0118bd0d648b0c131d315d4f))
* **inventory:** select the vmid attribute the published inventory emits ([#635](https://github.com/dryvist/ansible-proxmox/issues/635)) ([4114195](https://github.com/dryvist/ansible-proxmox/commit/4114195a1750c9f6249bd58ad42cfffbc570fc27))
* **pve_ha:** enable HA from inventory, fail loud on unresolved members ([832a749](https://github.com/dryvist/ansible-proxmox/commit/832a74923229e8b65b725617978b70e75e91d0a9))
* **pve_ha:** exclude postgres-apps from HA until it has a viable replica ([39cd5f4](https://github.com/dryvist/ansible-proxmox/commit/39cd5f4316bb068ef58e775cd73ce5b5993eafdc))
* **pve_ha:** select the vmid attribute the published inventory emits ([d97a290](https://github.com/dryvist/ansible-proxmox/commit/d97a290ecde95e3d1a01dcee8f186911fd4ad8fe))
* **syncoid:** create replication target parents and seed every group ([#630](https://github.com/dryvist/ansible-proxmox/issues/630)) ([d3fc67f](https://github.com/dryvist/ansible-proxmox/commit/d3fc67f540bd9a684169a2ffb168d23878249430))
* **tests:** carry ansible_pct_vmid in the inventory fixture ([#639](https://github.com/dryvist/ansible-proxmox/issues/639)) ([d698736](https://github.com/dryvist/ansible-proxmox/commit/d698736e936fe26996bf51f2345b156dceac1d72))

## [1.76.0](https://github.com/dryvist/ansible-proxmox/compare/v1.75.2...v1.76.0) (2026-08-15)


### Features

* **wol:** persist Wake-on-LAN across reboots on opted-in hosts ([#620](https://github.com/dryvist/ansible-proxmox/issues/620)) ([574b5e2](https://github.com/dryvist/ansible-proxmox/commit/574b5e28f44e1ed29d3a26366c89d6bda09b9ea9))


### Bug Fixes

* **dr:** snapshot and replicate the object-store data volume ([#616](https://github.com/dryvist/ansible-proxmox/issues/616)) ([1b788fe](https://github.com/dryvist/ansible-proxmox/commit/1b788fe28ab30726e94676d50a39722b7edffb0d))
* **ha:** name the ingress anti-affinity members as the generator emits them ([#622](https://github.com/dryvist/ansible-proxmox/issues/622)) ([0130d8e](https://github.com/dryvist/ansible-proxmox/commit/0130d8e7641c1e78ee353f2d252bcb5da1e277e3))
* **inventory:** name the AMD desktop host_vars for its inventory host ([#621](https://github.com/dryvist/ansible-proxmox/issues/621)) ([481cd5d](https://github.com/dryvist/ansible-proxmox/commit/481cd5d3d02d2512ce4fc328ea3d6a3f530aa94b))

## [1.75.2](https://github.com/dryvist/ansible-proxmox/compare/v1.75.1...v1.75.2) (2026-08-14)


### Bug Fixes

* **roles:** take the Proxmox node name from proxmox_node_name ([#614](https://github.com/dryvist/ansible-proxmox/issues/614)) ([3204f2c](https://github.com/dryvist/ansible-proxmox/commit/3204f2c681e29c43f3ce9058903366779d46b34d))

## [1.75.1](https://github.com/dryvist/ansible-proxmox/compare/v1.75.0...v1.75.1) (2026-08-13)


### Bug Fixes

* **sanoid:** cover the postgres dump archive, which had no snapshot at all ([#608](https://github.com/dryvist/ansible-proxmox/issues/608)) ([ea0b70a](https://github.com/dryvist/ansible-proxmox/commit/ea0b70adad0d0441992798891a197cdded2d740b))

## [1.75.0](https://github.com/dryvist/ansible-proxmox/compare/v1.74.0...v1.75.0) (2026-08-04)


### Features

* **backup:** assert what a backup protected, and select guests by pool ([#600](https://github.com/dryvist/ansible-proxmox/issues/600)) ([c299d0e](https://github.com/dryvist/ansible-proxmox/commit/c299d0e15df2166cb491060ef4c4f8fff0d2972a))
* **pve_ha:** enroll the Plex container for in-place crash auto-restart ([#604](https://github.com/dryvist/ansible-proxmox/issues/604)) ([aa3a643](https://github.com/dryvist/ansible-proxmox/commit/aa3a6434dd398cde4d030c8b0e2aec20a48e72da)), closes [#396](https://github.com/dryvist/ansible-proxmox/issues/396)
* **replication:** snapshot the storage node and follow it with the DR pulls ([#598](https://github.com/dryvist/ansible-proxmox/issues/598)) ([f605a0e](https://github.com/dryvist/ansible-proxmox/commit/f605a0ea58aebed5fd94db93d9c0a7fad595fe5f))


### Bug Fixes

* **postgres_standby:** cross the postgres-ai dump pull between its two nodes ([#603](https://github.com/dryvist/ansible-proxmox/issues/603)) ([bd8dfd2](https://github.com/dryvist/ansible-proxmox/commit/bd8dfd27e974b22b8b69449607858506b8ac904c))

## [1.74.0](https://github.com/dryvist/ansible-proxmox/compare/v1.73.1...v1.74.0) (2026-08-04)


### Features

* **crash-diagnostics:** track raw sector counters and rescan disks on hotplug ([#597](https://github.com/dryvist/ansible-proxmox/issues/597)) ([bd4178e](https://github.com/dryvist/ansible-proxmox/commit/bd4178ec51ceef2c4c45871387576fed1e7b8de0))

## [1.73.1](https://github.com/dryvist/ansible-proxmox/compare/v1.73.0...v1.73.1) (2026-08-03)


### Bug Fixes

* **nas_storage:** compare the ZFS quota in bytes so the guard can hold ([#590](https://github.com/dryvist/ansible-proxmox/issues/590)) ([ec5adf2](https://github.com/dryvist/ansible-proxmox/commit/ec5adf2fe5770a39da46a384b522420a1fb3fe7d))
* **ssh_ca_trust:** report changed only when the trust files changed ([#592](https://github.com/dryvist/ansible-proxmox/issues/592)) ([3fbfedd](https://github.com/dryvist/ansible-proxmox/commit/3fbfedd897e664e80ada56aed808825b644e03d5))

## [1.73.0](https://github.com/dryvist/ansible-proxmox/compare/v1.72.2...v1.73.0) (2026-08-03)


### Features

* **pve_ha:** enroll every container under HA pinned to its home node ([#583](https://github.com/dryvist/ansible-proxmox/issues/583)) ([23f0af1](https://github.com/dryvist/ansible-proxmox/commit/23f0af1ea7b7552f4610cba4b0be109de3f982c7))


### Bug Fixes

* **ansible:** bound a dead SSH connection so a converge cannot hang ([#585](https://github.com/dryvist/ansible-proxmox/issues/585)) ([0466cd3](https://github.com/dryvist/ansible-proxmox/commit/0466cd3e7850fec60d0c967cb1dad5461694571a))
* **evacuation:** render skipped resume evidence safely ([#580](https://github.com/dryvist/ansible-proxmox/issues/580)) ([14205a1](https://github.com/dryvist/ansible-proxmox/commit/14205a1f5f4bf2a8e853a0812691251b95c3f9c5))
* **evacuation:** resume verified managed transfers ([#578](https://github.com/dryvist/ansible-proxmox/issues/578)) ([c05c94c](https://github.com/dryvist/ansible-proxmox/commit/c05c94c5e7a18fa043664eab1060527ac595440d))
* **evacuation:** use mapping lookup for resume copy evidence ([#579](https://github.com/dryvist/ansible-proxmox/issues/579)) ([47808d6](https://github.com/dryvist/ansible-proxmox/commit/47808d6e49d49ca40c6624fa524bf2ab84c1b9eb))
* **idrac_kiosk:** skip Debian AMD firmware where pve-firmware provides it ([#582](https://github.com/dryvist/ansible-proxmox/issues/582)) ([6cced4a](https://github.com/dryvist/ansible-proxmox/commit/6cced4a244644b483e71bf6bb201818d46e951c3))
* **idrac_kiosk:** stop the kiosk from powering nodes off ([#584](https://github.com/dryvist/ansible-proxmox/issues/584)) ([53294a8](https://github.com/dryvist/ansible-proxmox/commit/53294a8d2d104fa35b84ee44346efcbd81c0cf42))
* **pve3:** stop the converge powering off the node that carries the ingress ([#587](https://github.com/dryvist/ansible-proxmox/issues/587)) ([fa8423f](https://github.com/dryvist/ansible-proxmox/commit/fa8423f5e6fd45f40851dbaebaf9a66402b1533c))

## [1.72.2](https://github.com/dryvist/ansible-proxmox/compare/v1.72.1...v1.72.2) (2026-08-03)


### Bug Fixes

* **crash_diagnostics:** reload sysctl with --system ([#572](https://github.com/dryvist/ansible-proxmox/issues/572)) ([9f446a7](https://github.com/dryvist/ansible-proxmox/commit/9f446a7e21fe190eaf82e304af198029103abecc))
* **evacuation:** validate managed transfer endpoints ([f65d396](https://github.com/dryvist/ansible-proxmox/commit/f65d396562304ca599ba4050ec7d667510c83612))
* **nas_storage:** guard the ZFS quota tasks on the pool too ([#573](https://github.com/dryvist/ansible-proxmox/issues/573)) ([ab2ab31](https://github.com/dryvist/ansible-proxmox/commit/ab2ab3135958462fabde75f3d27c3d7b2b1402b5))
* **nas_storage:** skip ZFS work on nodes without the pool ([#571](https://github.com/dryvist/ansible-proxmox/issues/571)) ([1370834](https://github.com/dryvist/ansible-proxmox/commit/13708347380172cbd656e8391588c20fab9801fd))

## [1.72.1](https://github.com/dryvist/ansible-proxmox/compare/v1.72.0...v1.72.1) (2026-08-03)


### Bug Fixes

* **crash_diagnostics:** select one boot UUID and create the GRUB dir ([#564](https://github.com/dryvist/ansible-proxmox/issues/564)) ([ede6ac0](https://github.com/dryvist/ansible-proxmox/commit/ede6ac0da24f93ba2da8dd15d5f4acc5e7ab21de))
* **node_watchdog:** never restart watchdog-mux on a live node ([#566](https://github.com/dryvist/ansible-proxmox/issues/566)) ([9927caf](https://github.com/dryvist/ansible-proxmox/commit/9927caf17494a5d3203f181eba7b93cf36800600))
* **node_watchdog:** skip the liveness daemon where pve-ha-manager conflicts ([#565](https://github.com/dryvist/ansible-proxmox/issues/565)) ([ab7b74d](https://github.com/dryvist/ansible-proxmox/commit/ab7b74dae7d88776a85d0ee57d871344c59a4ab2))
* **zfs_swap:** skip the role on nodes without a ZFS root pool ([#563](https://github.com/dryvist/ansible-proxmox/issues/563)) ([4f2015d](https://github.com/dryvist/ansible-proxmox/commit/4f2015d0cf3a638d59170cdc3db1690544d2e6b0))

## [1.72.0](https://github.com/dryvist/ansible-proxmox/compare/v1.71.0...v1.72.0) (2026-08-02)


### Features

* **evacuation:** add frozen host-bind copy gate ([#556](https://github.com/dryvist/ansible-proxmox/issues/556)) ([298fa19](https://github.com/dryvist/ansible-proxmox/commit/298fa19973ed6fa6b5a1b771c528977aabfc9d44))

## [1.71.0](https://github.com/dryvist/ansible-proxmox/compare/v1.70.1...v1.71.0) (2026-08-02)


### Features

* **evacuation:** add pve540 restore gate ([#549](https://github.com/dryvist/ansible-proxmox/issues/549)) ([3f03fd5](https://github.com/dryvist/ansible-proxmox/commit/3f03fd5f846f2034580f255f3533c365df4da709))


### Bug Fixes

* **evacuation:** use node storage status API ([#552](https://github.com/dryvist/ansible-proxmox/issues/552)) ([b2d4f81](https://github.com/dryvist/ansible-proxmox/commit/b2d4f8147d1b09207f2e8faa15f3b0ac74fdb44b))

## [1.70.1](https://github.com/dryvist/ansible-proxmox/compare/v1.70.0...v1.70.1) (2026-08-02)


### Bug Fixes

* **evacuation:** match NFS scan output fields ([#547](https://github.com/dryvist/ansible-proxmox/issues/547)) ([11b4424](https://github.com/dryvist/ansible-proxmox/commit/11b4424bb18ecf6f6f40c0efcd7985bbf4d6ad87))

## [1.70.0](https://github.com/dryvist/ansible-proxmox/compare/v1.69.0...v1.70.0) (2026-08-02)


### Features

* add snapshot-free guest archive gate ([#541](https://github.com/dryvist/ansible-proxmox/issues/541)) ([653a505](https://github.com/dryvist/ansible-proxmox/commit/653a5058573ff725d197eab7c1b369538fac23ab))
* **evacuation:** add pve2 staging prerequisite ([#542](https://github.com/dryvist/ansible-proxmox/issues/542)) ([adba262](https://github.com/dryvist/ansible-proxmox/commit/adba26250630a10f51f43ca91af90108f331b0cc))
* **evacuation:** gate bulk data comparison ([#543](https://github.com/dryvist/ansible-proxmox/issues/543)) ([533052e](https://github.com/dryvist/ansible-proxmox/commit/533052e975317234b12d2fc9af310eb32b3c2d3e))

## [1.69.0](https://github.com/dryvist/ansible-proxmox/compare/v1.68.1...v1.69.0) (2026-08-02)


### Features

* guard pve2 evacuation and preserve pve540 data ([#537](https://github.com/dryvist/ansible-proxmox/issues/537)) ([721377c](https://github.com/dryvist/ansible-proxmox/commit/721377c4dcb2a7ed2898cfce6902a072a4c81567))

## [1.68.1](https://github.com/dryvist/ansible-proxmox/compare/v1.68.0...v1.68.1) (2026-08-02)


### Bug Fixes

* **ci:** drop unused id-token: write from ci-fix.yml ([#531](https://github.com/dryvist/ansible-proxmox/issues/531)) ([1671680](https://github.com/dryvist/ansible-proxmox/commit/1671680b20ddda0b41d0b47a7e14dfdf0d7de297))

## [1.68.0](https://github.com/dryvist/ansible-proxmox/compare/v1.67.0...v1.68.0) (2026-08-02)


### Features

* **proxmox_monitoring:** give the capacity monitor a second transport and a heartbeat ([#510](https://github.com/dryvist/ansible-proxmox/issues/510)) ([4c5d665](https://github.com/dryvist/ansible-proxmox/commit/4c5d665068749598d95b07d6043a117a6436a965))


### Bug Fixes

* **ci:** make the data contract run on every pull request ([#507](https://github.com/dryvist/ansible-proxmox/issues/507)) ([88c794b](https://github.com/dryvist/ansible-proxmox/commit/88c794b71af856617ecde23a401775b4aadbeaa3))
* **inventory:** take inventory_resolve from the collection, not a roles: pin ([#499](https://github.com/dryvist/ansible-proxmox/issues/499)) ([c895d37](https://github.com/dryvist/ansible-proxmox/commit/c895d37f3d5a9a10db8900ad099e59d5f5cdefce))
* **proxmox_monitoring:** give the capacity alarm somewhere to report ([#514](https://github.com/dryvist/ansible-proxmox/issues/514)) ([1a25388](https://github.com/dryvist/ansible-proxmox/commit/1a2538871fe4396268e91b67759494b1adbed8d9))
* **proxmox_monitoring:** keep sensor stderr out of parser ([23d8103](https://github.com/dryvist/ansible-proxmox/commit/23d8103a8abb8ba7ee32367de03c59164e19286b))
* **proxmox_monitoring:** stop a dropped alert from retiring its capacity band ([#509](https://github.com/dryvist/ansible-proxmox/issues/509)) ([a4b5845](https://github.com/dryvist/ansible-proxmox/commit/a4b5845cb7ab94c2872a58f7652c33a07a7381f2))
* **sanoid:** snapshot postgres-ai-1's live PGDATA on pve3 ([#515](https://github.com/dryvist/ansible-proxmox/issues/515)) ([b9158a8](https://github.com/dryvist/ansible-proxmox/commit/b9158a8c82cefacc2630682df5521b47e5489d79))
* **storage:** disable snapshots during migration ([05c62c1](https://github.com/dryvist/ansible-proxmox/commit/05c62c1287adf7cbbf94e9802e09c9112d950522))

## [1.67.0](https://github.com/dryvist/ansible-proxmox/compare/v1.66.0...v1.67.0) (2026-07-31)


### Features

* **syncoid:** per-job schedule groups; stop protecting object storage ([#498](https://github.com/dryvist/ansible-proxmox/issues/498)) ([3da1f1d](https://github.com/dryvist/ansible-proxmox/commit/3da1f1d76536b96b30e0797eb30442c2930ee4c9))


### Bug Fixes

* **inventory:** refuse to guess the Splunk VMID instead of falling back ([#501](https://github.com/dryvist/ansible-proxmox/issues/501)) ([5ddde26](https://github.com/dryvist/ansible-proxmox/commit/5ddde265fc73f3419610c7661e83e873d09e9d60))
* **pve_repositories:** let nodes follow the apt-cacher pair, not one instance ([#503](https://github.com/dryvist/ansible-proxmox/issues/503)) ([e9e204b](https://github.com/dryvist/ansible-proxmox/commit/e9e204b023988d43f2a2f52f1e6e3858ae2b13cb))

## [1.66.0](https://github.com/dryvist/ansible-proxmox/compare/v1.65.0...v1.66.0) (2026-07-30)


### Features

* **monitoring:** collect chassis power, fans and temperature ([#490](https://github.com/dryvist/ansible-proxmox/issues/490)) ([b6690aa](https://github.com/dryvist/ansible-proxmox/commit/b6690aa5f98cfb2c8bc4f87df413b824f851ab9e))
* **monitoring:** emit the health signals nothing native reports ([#487](https://github.com/dryvist/ansible-proxmox/issues/487)) ([cadf741](https://github.com/dryvist/ansible-proxmox/commit/cadf741e4d147fa1ad89816fe732f273899c9817))


### Bug Fixes

* **pve_ha:** re-create replication jobs whose sync can never recover ([#491](https://github.com/dryvist/ansible-proxmox/issues/491)) ([58a1543](https://github.com/dryvist/ansible-proxmox/commit/58a154386c7b5a0aa7da7b3b1e74e47bc30f65d2))

## [1.65.0](https://github.com/dryvist/ansible-proxmox/compare/v1.64.1...v1.65.0) (2026-07-29)


### Features

* **monitoring:** emit pvesr replication status as Splunk telemetry ([#462](https://github.com/dryvist/ansible-proxmox/issues/462)) ([1f8411d](https://github.com/dryvist/ansible-proxmox/commit/1f8411d0109861e0ec406073d4c561604adb2a2a))
* **network:** detect host management address drift off the untagged bridge ([#474](https://github.com/dryvist/ansible-proxmox/issues/474)) ([19e25ab](https://github.com/dryvist/ansible-proxmox/commit/19e25abcbde4a2fca4005adbfb761149c3159a06))
* **node_watchdog:** reset a wedged node instead of leaving it dark ([#481](https://github.com/dryvist/ansible-proxmox/issues/481)) ([48e5d1b](https://github.com/dryvist/ansible-proxmox/commit/48e5d1b72c887209c7a38339202fec6a1aaf8361))


### Bug Fixes

* **common:** derive host DNS from the node's own gateway ([a33ba8b](https://github.com/dryvist/ansible-proxmox/commit/a33ba8bbfc680f1e944bcf3d7ce82dbc7cde2f31))
* **common:** relay outbound mail through Mailpit instead of direct-to-MX ([#456](https://github.com/dryvist/ansible-proxmox/issues/456)) ([63b5ad9](https://github.com/dryvist/ansible-proxmox/commit/63b5ad9613862056113d7d9c66b26f42c88c4706))
* **crash_diagnostics:** persist panic sysctls where systemd actually reads them ([#482](https://github.com/dryvist/ansible-proxmox/issues/482)) ([d73d985](https://github.com/dryvist/ansible-proxmox/commit/d73d98520d1fde22b135b41aa59190a810ac2118))
* **dns:** derive host resolver from each node's own gateway ([a33ba8b](https://github.com/dryvist/ansible-proxmox/commit/a33ba8bbfc680f1e944bcf3d7ce82dbc7cde2f31))
* **kernel_tuning:** stop forcing HPET, let the kernel pick its clocksource ([#484](https://github.com/dryvist/ansible-proxmox/issues/484)) ([5b2a831](https://github.com/dryvist/ansible-proxmox/commit/5b2a8311d4e84429a4d85a56881128d7e6befaff))
* **pve_upgrade:** roll one node at a time and drain HA guests before reboot ([#485](https://github.com/dryvist/ansible-proxmox/issues/485)) ([56cdab4](https://github.com/dryvist/ansible-proxmox/commit/56cdab4b472486b1e32a612388f2f1cd71f402e9))
* **syncoid:** drive the DR leg off cron, snapshot the dump archive hourly, and clear trigger residue ([#477](https://github.com/dryvist/ansible-proxmox/issues/477)) ([1713f75](https://github.com/dryvist/ansible-proxmox/commit/1713f75a1d479b5c3f78c0f7d7dc5068a028dcf5))
* **syncoid:** wire the healthcheck ping so a failed replication pages ([#476](https://github.com/dryvist/ansible-proxmox/issues/476)) ([a472cc7](https://github.com/dryvist/ansible-proxmox/commit/a472cc7fe0a66792f6797e854e18224a34cc805f))

## [1.64.1](https://github.com/dryvist/ansible-proxmox/compare/v1.64.0...v1.64.1) (2026-07-27)


### Bug Fixes

* **deps:** bump homelab-contracts to the cribl-latest merge commit ([#469](https://github.com/dryvist/ansible-proxmox/issues/469)) ([98262d1](https://github.com/dryvist/ansible-proxmox/commit/98262d119332079df3d4091cb920f3cc9d2ffdca))
* **media_lxc_features:** make config datasets vzdump-readable ([#457](https://github.com/dryvist/ansible-proxmox/issues/457)) ([cd0196a](https://github.com/dryvist/ansible-proxmox/commit/cd0196a2bce5f031c34a0e70bb2538d586041969))
* **syncoid:** propagate per-dataset replication failures to exit status ([#455](https://github.com/dryvist/ansible-proxmox/issues/455)) ([1943513](https://github.com/dryvist/ansible-proxmox/commit/194351356d4b8430969b5cb565ad0a4e41641792))

## [1.64.0](https://github.com/dryvist/ansible-proxmox/compare/v1.63.0...v1.64.0) (2026-07-27)


### Features

* **inventory:** add pve540 (Dell R540) as a rack server ([611d83a](https://github.com/dryvist/ansible-proxmox/commit/611d83a66353249ea534a81c5c8069684787b02a))

## [1.63.0](https://github.com/dryvist/ansible-proxmox/compare/v1.62.3...v1.63.0) (2026-07-27)


### Features

* **cribl:** enforce Cribl Edge on every Proxmox host ([545680f](https://github.com/dryvist/ansible-proxmox/commit/545680fec822901487c699bfda70d7c0e61fc899))
* **cribl:** enforce Cribl Edge on every Proxmox host ([fe21f12](https://github.com/dryvist/ansible-proxmox/commit/fe21f12f990e1345a7abb45b0b47a1787df7b0d6))


### Bug Fixes

* **cribl:** consume the shared roles as the dryvist.homelab collection ([578733e](https://github.com/dryvist/ansible-proxmox/commit/578733e01c8d25d831c219304ff497dbeda350d5))

## [1.62.3](https://github.com/dryvist/ansible-proxmox/compare/v1.62.2...v1.62.3) (2026-07-22)


### Bug Fixes

* **container_start:** use live Proxmox token contract ([1b10b2c](https://github.com/dryvist/ansible-proxmox/commit/1b10b2cac8befa8a0484d9e1095c7cd0d0ab140f))
* **container_start:** use live Proxmox token contract ([bdeefd5](https://github.com/dryvist/ansible-proxmox/commit/bdeefd5aae3b3071c7729e4e75d97fc4ef1b01a3))

## [1.62.2](https://github.com/dryvist/ansible-proxmox/compare/v1.62.1...v1.62.2) (2026-07-22)


### Bug Fixes


## [1.62.1](https://github.com/dryvist/ansible-proxmox/compare/v1.62.0...v1.62.1) (2026-07-22)


### Bug Fixes

* **container_start:** add API start-only recovery ([d9a6bdc](https://github.com/dryvist/ansible-proxmox/commit/d9a6bdc8410f3ce5a87c3470bf6c736f43ab5f49))
* **container_start:** add API start-only recovery ([dce5666](https://github.com/dryvist/ansible-proxmox/commit/dce56667a89c972df82f98973b1c9496a4d29aec))

## [1.62.0](https://github.com/dryvist/ansible-proxmox/compare/v1.61.1...v1.62.0) (2026-07-19)


### Features

* **zfs_pools:** register individual datasets as Proxmox zfspool storage ([#432](https://github.com/dryvist/ansible-proxmox/issues/432)) ([b999c0e](https://github.com/dryvist/ansible-proxmox/commit/b999c0ea6977ebd312b0370e23aeb901514d64a2))

## [1.61.1](https://github.com/dryvist/ansible-proxmox/compare/v1.61.0...v1.61.1) (2026-07-17)


### Bug Fixes

* **docker_lxc_features:** cover the hindsight memory-plane replicas ([#428](https://github.com/dryvist/ansible-proxmox/issues/428)) ([c4ec07d](https://github.com/dryvist/ansible-proxmox/commit/c4ec07d5cd99bcf0ddb5ae27b76ccf0c6171bd2f))

## [1.61.0](https://github.com/dryvist/ansible-proxmox/compare/v1.60.0...v1.61.0) (2026-07-17)


### Features

* **root_authorized_keys:** manage rotatable root break-glass keys ([#429](https://github.com/dryvist/ansible-proxmox/issues/429)) ([dd7cbd5](https://github.com/dryvist/ansible-proxmox/commit/dd7cbd578c463980cf45d979cf0c8280b737a3d9))

## [1.60.0](https://github.com/dryvist/ansible-proxmox/compare/v1.59.0...v1.60.0) (2026-07-17)


### Features

* **pve_ha:** record the data-platform tier in the default guest list ([#420](https://github.com/dryvist/ansible-proxmox/issues/420)) ([6c0444e](https://github.com/dryvist/ansible-proxmox/commit/6c0444e4e96412c8bd0a731c49ebbb448c0a7426))

## [1.59.0](https://github.com/dryvist/ansible-proxmox/compare/v1.58.0...v1.59.0) (2026-07-17)


### Features

* **ssh:** fail-loud cert fallback + strict pinned host-key verification ([#425](https://github.com/dryvist/ansible-proxmox/issues/425)) ([431125d](https://github.com/dryvist/ansible-proxmox/commit/431125d06aa81416243a739e3eafea06e25056cb))

## [1.58.0](https://github.com/dryvist/ansible-proxmox/compare/v1.57.0...v1.58.0) (2026-07-17)


### Features

* **ssh_ca_trust:** roll out CA trust to PVE nodes + LXCs; fix pct sshd -t ([#422](https://github.com/dryvist/ansible-proxmox/issues/422)) ([f8bb0ef](https://github.com/dryvist/ansible-proxmox/commit/f8bb0ef22bc25248652b63fa948f5f6e1fb3b297))

## [1.57.0](https://github.com/dryvist/ansible-proxmox/compare/v1.56.0...v1.57.0) (2026-07-17)


### Features

* **postgres_standby:** pull the ai-VLAN memory cluster's dump archive ([#419](https://github.com/dryvist/ansible-proxmox/issues/419)) ([be8a3f3](https://github.com/dryvist/ansible-proxmox/commit/be8a3f37b94108825080cef435526d7aff878ee2))


### Bug Fixes

* **ssh_ca_trust:** gate role activation behind a two-condition switch ([#417](https://github.com/dryvist/ansible-proxmox/issues/417)) ([97ef458](https://github.com/dryvist/ansible-proxmox/commit/97ef45899f170e4bbbf5b77620ef01b2b01d171f))

## [1.56.0](https://github.com/dryvist/ansible-proxmox/compare/v1.55.0...v1.56.0) (2026-07-16)


### Features

* **pve_ha:** pvesr replication + HA enrollment for singleton app guests ([#415](https://github.com/dryvist/ansible-proxmox/issues/415)) ([76de176](https://github.com/dryvist/ansible-proxmox/commit/76de176c42d2f3a8d1cf1982d573d71faa00ff02))
* **zfs_replication:** mirror vzdump guest backups to S3 ([#414](https://github.com/dryvist/ansible-proxmox/issues/414)) ([92ceff6](https://github.com/dryvist/ansible-proxmox/commit/92ceff635360d0a342b6460ca6fd21ffe73f32f6))

## [1.55.0](https://github.com/dryvist/ansible-proxmox/compare/v1.54.0...v1.55.0) (2026-07-16)


### Features


## [1.54.0](https://github.com/dryvist/ansible-proxmox/compare/v1.53.0...v1.54.0) (2026-07-16)


### Features

* **ssh_ca_trust:** distribute OpenBao SSH client-CA trust to PVE nodes and LXCs ([#410](https://github.com/dryvist/ansible-proxmox/issues/410)) ([ffd9c53](https://github.com/dryvist/ansible-proxmox/commit/ffd9c53b3370adabb047393cc17f5aff8f354ea6))

## [1.53.0](https://github.com/dryvist/ansible-proxmox/compare/v1.52.0...v1.53.0) (2026-07-13)


### Features


## [1.52.0](https://github.com/dryvist/ansible-proxmox/compare/v1.51.1...v1.52.0) (2026-07-11)


### Features

* **media_lxc_features:** NFS library mount + staged relocation prereqs ([#395](https://github.com/dryvist/ansible-proxmox/issues/395)) ([#397](https://github.com/dryvist/ansible-proxmox/issues/397)) ([1e5ca32](https://github.com/dryvist/ansible-proxmox/commit/1e5ca3277e6c0b17e904f2d4c8582cf4604d59e2))

## [1.51.1](https://github.com/dryvist/ansible-proxmox/compare/v1.51.0...v1.51.1) (2026-07-10)


### Bug Fixes

* **standby:** accept-new host keys on pull SSH + valid Documentation URLs ([a40c01c](https://github.com/dryvist/ansible-proxmox/commit/a40c01cb0a32e950da6f283187a9225bdd422f17))

## [1.51.0](https://github.com/dryvist/ansible-proxmox/compare/v1.50.0...v1.51.0) (2026-07-10)


### Features

* **dr:** postgres_standby role — replicated dump archive + Tier-2 upload ([27cd21a](https://github.com/dryvist/ansible-proxmox/commit/27cd21a9ffd7ff5c622b26e3fe67a57dee70ab8b))

## [1.50.0](https://github.com/dryvist/ansible-proxmox/compare/v1.49.2...v1.50.0) (2026-07-10)


### Features

* **docker_lxc_features:** select agentgateway-tagged docker guests ([#393](https://github.com/dryvist/ansible-proxmox/issues/393)) ([c588683](https://github.com/dryvist/ansible-proxmox/commit/c58868300e286e795cfd96f4f8543addcaa026ab))

## [1.49.2](https://github.com/dryvist/ansible-proxmox/compare/v1.49.1...v1.49.2) (2026-07-08)


### Bug Fixes

* **idrac_kiosk:** FQDN default instead of a hardcoded internal IP ([#388](https://github.com/dryvist/ansible-proxmox/issues/388)) ([e6fbcba](https://github.com/dryvist/ansible-proxmox/commit/e6fbcba3f84d0cb961ee317bba628141ae3f9508)), closes [#378](https://github.com/dryvist/ansible-proxmox/issues/378)

## [1.49.1](https://github.com/dryvist/ansible-proxmox/compare/v1.49.0...v1.49.1) (2026-07-08)


### Bug Fixes

* **ntp,lint:** converge container guard drift + fix stale lint glob ([#385](https://github.com/dryvist/ansible-proxmox/issues/385)) ([1383f90](https://github.com/dryvist/ansible-proxmox/commit/1383f901306b3ccdcf0be89c512e3262a830116e))

## [1.49.0](https://github.com/dryvist/ansible-proxmox/compare/v1.48.1...v1.49.0) (2026-07-08)


### Features

* **common:** enforce UTC timezone on every node ([#383](https://github.com/dryvist/ansible-proxmox/issues/383)) ([1928bc7](https://github.com/dryvist/ansible-proxmox/commit/1928bc7ab95030046d1d02c8d03b640aee384e8d))

## [1.48.1](https://github.com/dryvist/ansible-proxmox/compare/v1.48.0...v1.48.1) (2026-07-08)


### Bug Fixes

* **pve_syslog_forwarder:** pin imfile state dir so the isolated -N1 validate passes ([#381](https://github.com/dryvist/ansible-proxmox/issues/381)) ([8f0e43c](https://github.com/dryvist/ansible-proxmox/commit/8f0e43c3611a7990b74a7ff2b00a7f56c0e40e9a))

## [1.48.0](https://github.com/dryvist/ansible-proxmox/compare/v1.47.3...v1.48.0) (2026-07-08)


### Features

* **pve_syslog_forwarder:** ship pve-firewall drop logs to the os index ([#379](https://github.com/dryvist/ansible-proxmox/issues/379)) ([8a3f9a8](https://github.com/dryvist/ansible-proxmox/commit/8a3f9a8dec69012918d1202aec787fa8e24c968e))

## [1.47.3](https://github.com/dryvist/ansible-proxmox/compare/v1.47.2...v1.47.3) (2026-07-08)


### Bug Fixes

* **pve_node_exporter:** pin the 1.9.1 tarball checksums from the release sums ([#376](https://github.com/dryvist/ansible-proxmox/issues/376)) ([bdb8340](https://github.com/dryvist/ansible-proxmox/commit/bdb83405e2ef3ed71cc45dadd2dbd1827149a78a))

## [1.47.2](https://github.com/dryvist/ansible-proxmox/compare/v1.47.1...v1.47.2) (2026-07-08)


### Bug Fixes

* **media_lxc_features:** add the *arr recycle bin to the /data skeleton ([#374](https://github.com/dryvist/ansible-proxmox/issues/374)) ([1610ff1](https://github.com/dryvist/ansible-proxmox/commit/1610ff1b3e9fc812d869d5824cd349dea1e8cec5))

## [1.47.1](https://github.com/dryvist/ansible-proxmox/compare/v1.47.0...v1.47.1) (2026-07-08)


### Bug Fixes

* **media_lxc_features:** honor idmap punch-through in config-owner chown ([#372](https://github.com/dryvist/ansible-proxmox/issues/372)) ([2bc9686](https://github.com/dryvist/ansible-proxmox/commit/2bc9686165b43d4e3cdf29d78cb30b0139abb1d5))

## [1.47.0](https://github.com/dryvist/ansible-proxmox/compare/v1.46.0...v1.47.0) (2026-07-07)


### Features

* **pve_node_exporter:** install prometheus node_exporter on PVE hosts ([#369](https://github.com/dryvist/ansible-proxmox/issues/369)) ([edda6d0](https://github.com/dryvist/ansible-proxmox/commit/edda6d0b02057f5e88655f34b3a37ff2533740d4))

## [1.46.0](https://github.com/dryvist/ansible-proxmox/compare/v1.45.0...v1.46.0) (2026-07-07)


### Features

* **pve_syslog_forwarder:** forward PVE node logs to the central syslog pipeline ([#368](https://github.com/dryvist/ansible-proxmox/issues/368)) ([c6c9ee9](https://github.com/dryvist/ansible-proxmox/commit/c6c9ee9987c9f23c1f9c8318fa9581bdf23efb88))

## [1.45.0](https://github.com/dryvist/ansible-proxmox/compare/v1.44.0...v1.45.0) (2026-07-07)


### Features

* **docker_lxc_features:** add AI docker LXC host features ([#366](https://github.com/dryvist/ansible-proxmox/issues/366)) ([f03dfac](https://github.com/dryvist/ansible-proxmox/commit/f03dfac9e5c20d81b307a5a6c655f79a0424f2d6))

## [1.44.0](https://github.com/dryvist/ansible-proxmox/compare/v1.43.1...v1.44.0) (2026-07-07)


### Features

* **lxc_features:** add n8n + langgraph feature entries ([#364](https://github.com/dryvist/ansible-proxmox/issues/364)) ([4961c60](https://github.com/dryvist/ansible-proxmox/commit/4961c60d4db2ef3a86f676b223017734cb1890aa))

## [1.43.1](https://github.com/dryvist/ansible-proxmox/compare/v1.43.0...v1.43.1) (2026-07-06)


### Bug Fixes

* **pve_ha:** derive HA config host from cluster primary, not literal pve ([#361](https://github.com/dryvist/ansible-proxmox/issues/361)) ([a016b10](https://github.com/dryvist/ansible-proxmox/commit/a016b10d5405bbe925343e6f8690e8a5c8b1fcd0))

## [1.43.0](https://github.com/dryvist/ansible-proxmox/compare/v1.42.0...v1.43.0) (2026-07-06)


### Features

* **pve_cluster:** guard against stale corosync vote overrides (DR/HA W4) ([#359](https://github.com/dryvist/ansible-proxmox/issues/359)) ([2b55113](https://github.com/dryvist/ansible-proxmox/commit/2b551135fe8c8f0a880426cf77746802be5f5c7e))
* **pve_ha:** autonomous HA role for tier-0 guests (DR/HA W5) ([#358](https://github.com/dryvist/ansible-proxmox/issues/358)) ([842ff92](https://github.com/dryvist/ansible-proxmox/commit/842ff92af5f6dc7c7bb11f1d7f43e2014905632c))

## [1.42.0](https://github.com/dryvist/ansible-proxmox/compare/v1.41.1...v1.42.0) (2026-07-06)


### Features

* **inventory:** commission pve4 in the homelab cluster ([#356](https://github.com/dryvist/ansible-proxmox/issues/356)) ([a9e6213](https://github.com/dryvist/ansible-proxmox/commit/a9e6213f1a8fc76c874b452787b5e56cabcb6992))

## [1.41.1](https://github.com/dryvist/ansible-proxmox/compare/v1.41.0...v1.41.1) (2026-07-06)


### Bug Fixes

* **pve3:** keep pve3 powered on 24/7, disable auto-poweroff ([#354](https://github.com/dryvist/ansible-proxmox/issues/354)) ([b83d803](https://github.com/dryvist/ansible-proxmox/commit/b83d8033b18a5d23f512798a87207759e94dbe0a))

## [1.41.0](https://github.com/dryvist/ansible-proxmox/compare/v1.40.0...v1.41.0) (2026-07-05)


### Features

* **media:** add sortarr to media_lxc_features persistence map ([#351](https://github.com/dryvist/ansible-proxmox/issues/351)) ([a3a3844](https://github.com/dryvist/ansible-proxmox/commit/a3a3844d871a2e029bce6056c448e6874d8574e6))

## [1.40.0](https://github.com/dryvist/ansible-proxmox/compare/v1.39.4...v1.40.0) (2026-07-05)


### Features

* **kernel_tuning:** opt-in C6 idle-state disable via MSR at boot ([#349](https://github.com/dryvist/ansible-proxmox/issues/349)) ([d3c5bd9](https://github.com/dryvist/ansible-proxmox/commit/d3c5bd93f9cab3fbe630d755ac93f4835f0a8aa7))

## [1.39.4](https://github.com/dryvist/ansible-proxmox/compare/v1.39.3...v1.39.4) (2026-07-05)


### Bug Fixes

* **media:** resolve appdata owner by the actual in-container user ([#347](https://github.com/dryvist/ansible-proxmox/issues/347)) ([6d7c261](https://github.com/dryvist/ansible-proxmox/commit/6d7c261c98ef2c4fdca844dc40aa52476986d27e))

## [1.39.3](https://github.com/dryvist/ansible-proxmox/compare/v1.39.2...v1.39.3) (2026-07-04)


### Bug Fixes

* normalize issue-auto-resolve to the proven template and enable the loop ([#344](https://github.com/dryvist/ansible-proxmox/issues/344)) ([308069e](https://github.com/dryvist/ansible-proxmox/commit/308069e7aa848ef3163f071ee9b7bf4cf3ea3155))

## [1.39.2](https://github.com/dryvist/ansible-proxmox/compare/v1.39.1...v1.39.2) (2026-07-04)


### Bug Fixes

* **media:** prune stale mounts and drop retired appdata ([#342](https://github.com/dryvist/ansible-proxmox/issues/342)) ([e23ce2b](https://github.com/dryvist/ansible-proxmox/commit/e23ce2b7011f387fc08f67b7a32262b5035bfc60))

## [1.39.1](https://github.com/dryvist/ansible-proxmox/compare/v1.39.0...v1.39.1) (2026-07-04)


### Bug Fixes

* **lxc_features:** per-node vmid filter + LLM fabric docker guests ([#340](https://github.com/dryvist/ansible-proxmox/issues/340)) ([417c113](https://github.com/dryvist/ansible-proxmox/commit/417c11319febd2a2fadb87bb3773f9fe840d8ad4))

## [1.39.0](https://github.com/dryvist/ansible-proxmox/compare/v1.38.0...v1.39.0) (2026-07-03)


### Features

* **lxc_gpu_features:** rename GPU LXC service to llm-fast ([#333](https://github.com/dryvist/ansible-proxmox/issues/333)) ([ec289e5](https://github.com/dryvist/ansible-proxmox/commit/ec289e565db682e18f625bb23377bfcbb3504085))

## [1.38.0](https://github.com/dryvist/ansible-proxmox/compare/v1.37.0...v1.38.0) (2026-07-03)


### Features

* add issue-backlog-sweep caller ([#337](https://github.com/dryvist/ansible-proxmox/issues/337)) ([6a06b95](https://github.com/dryvist/ansible-proxmox/commit/6a06b95316b0f274ae1adce5e0516a282f66da23))

## [1.37.0](https://github.com/dryvist/ansible-proxmox/compare/v1.36.0...v1.37.0) (2026-07-03)


### Features

* add cluster node pve4 to Proxmox inventory ([#332](https://github.com/dryvist/ansible-proxmox/issues/332)) ([1b2f06b](https://github.com/dryvist/ansible-proxmox/commit/1b2f06b14d063130012466764a84bfc24cfe8bd7))

## [1.36.0](https://github.com/dryvist/ansible-proxmox/compare/v1.35.0...v1.36.0) (2026-07-03)


### Features

* add review-thread-resolver caller for instant bot-thread resolution ([#330](https://github.com/dryvist/ansible-proxmox/issues/330)) ([6ab0e1a](https://github.com/dryvist/ansible-proxmox/commit/6ab0e1ab80c4821ff20913957c1a23dc12196547))

## [1.35.0](https://github.com/dryvist/ansible-proxmox/compare/v1.34.3...v1.35.0) (2026-07-03)


### Features

* add AI PR care caller (dep review + release highlights) ([#328](https://github.com/dryvist/ansible-proxmox/issues/328)) ([1fbc71f](https://github.com/dryvist/ansible-proxmox/commit/1fbc71fb10e769b2f2a2aad6ed8c407603cf5877))

## [1.34.3](https://github.com/dryvist/ansible-proxmox/compare/v1.34.2...v1.34.3) (2026-07-02)


### Bug Fixes

* **ci:** restore CI Fix auto-trigger as a thin cc-ci-fix wrapper ([7f1d399](https://github.com/dryvist/ansible-proxmox/commit/7f1d3996fab49e99e7b534bf5d14ac7b42b973fc))

## [1.34.2](https://github.com/dryvist/ansible-proxmox/compare/v1.34.1...v1.34.2) (2026-07-02)


### Bug Fixes

* point callers at renamed cc- reusable workflows ([d3daa9f](https://github.com/dryvist/ansible-proxmox/commit/d3daa9f30a71390e2287c72f98940e07c1e4b87e))

## [1.34.1](https://github.com/dryvist/ansible-proxmox/compare/v1.34.0...v1.34.1) (2026-07-01)


### Bug Fixes

* **media_lxc_features:** seed config datasets before mounting; never mount a missing source ([#317](https://github.com/dryvist/ansible-proxmox/issues/317)) ([adc4f93](https://github.com/dryvist/ansible-proxmox/commit/adc4f93c7afd83aa04aa671f545397a9e0c7bb39))

## [1.34.0](https://github.com/dryvist/ansible-proxmox/compare/v1.33.1...v1.34.0) (2026-07-01)


### Features

* **ntp:** prefer the network gateway as primary source; fix Debian 13 validate ([#318](https://github.com/dryvist/ansible-proxmox/issues/318)) ([21693b7](https://github.com/dryvist/ansible-proxmox/commit/21693b7293b014cd7fa8ee0456f729db0fbec0da))

## [1.33.1](https://github.com/dryvist/ansible-proxmox/compare/v1.33.0...v1.33.1) (2026-06-29)


### Bug Fixes

* **syncoid:** move OnSuccess/OnFailure to [Unit] so the DR node auto-sleeps ([#314](https://github.com/dryvist/ansible-proxmox/issues/314)) ([cdc710c](https://github.com/dryvist/ansible-proxmox/commit/cdc710c8f855a3cfb2e879f2a6850155b767b77f))

## [1.33.0](https://github.com/dryvist/ansible-proxmox/compare/v1.32.0...v1.33.0) (2026-06-28)


### Features

* **backup:** autonomous DR-node wake → replicate → sleep cycle ([#301](https://github.com/dryvist/ansible-proxmox/issues/301)) ([ea5d16f](https://github.com/dryvist/ansible-proxmox/commit/ea5d16fe1c5931cbf430e6a62ccd82fd5251809a))

## [1.32.0](https://github.com/dryvist/ansible-proxmox/compare/v1.31.0...v1.32.0) (2026-06-27)


### Features

* **media_lxc_features:** persist *arr/qBittorrent/Prowlarr/Seerr config on bulk/appdata ([#307](https://github.com/dryvist/ansible-proxmox/issues/307)) ([b6359d3](https://github.com/dryvist/ansible-proxmox/commit/b6359d3795f73ae5c567e256807c56a9ac378ef2))

## [1.31.0](https://github.com/dryvist/ansible-proxmox/compare/v1.30.0...v1.31.0) (2026-06-21)


### Features

* **ci:** re-run molecule on upstream release ([#297](https://github.com/dryvist/ansible-proxmox/issues/297)) ([5a38fbe](https://github.com/dryvist/ansible-proxmox/commit/5a38fbe0c7ba2559ac6d72d2b2b167000879ac2d))

## [1.30.0](https://github.com/dryvist/ansible-proxmox/compare/v1.29.1...v1.30.0) (2026-06-21)


### Features

* **backup:** protect object-storage data volume via sanoid+syncoid ([#296](https://github.com/dryvist/ansible-proxmox/issues/296)) ([ec23db7](https://github.com/dryvist/ansible-proxmox/commit/ec23db7568b6ba571eb4cb1cc7f17a5897f90b94))

## [1.29.1](https://github.com/dryvist/ansible-proxmox/compare/v1.29.0...v1.29.1) (2026-06-18)


### Bug Fixes

* **media:** update plex molecule assertion for the appdata mount ([#293](https://github.com/dryvist/ansible-proxmox/issues/293)) ([27c79c5](https://github.com/dryvist/ansible-proxmox/commit/27c79c5ce0acf1685b111414bd1d0a9862afce38))

## [1.29.0](https://github.com/dryvist/ansible-proxmox/compare/v1.28.1...v1.29.0) (2026-06-18)


### Features

* **media_lxc_features:** persist Plex config on bulk/appdata to survive rebuilds ([#286](https://github.com/dryvist/ansible-proxmox/issues/286)) ([c058ac3](https://github.com/dryvist/ansible-proxmox/commit/c058ac3704812f1caab4d82c0ba2d74c774800ad))

## [1.28.1](https://github.com/dryvist/ansible-proxmox/compare/v1.28.0...v1.28.1) (2026-06-18)


### Bug Fixes

* **syncoid:** set PATH so cron finds syncoid in /usr/sbin ([#289](https://github.com/dryvist/ansible-proxmox/issues/289)) ([3d02442](https://github.com/dryvist/ansible-proxmox/commit/3d0244219cccef8ac0f1738985536e896be0fb83))

## [1.28.0](https://github.com/dryvist/ansible-proxmox/compare/v1.27.2...v1.28.0) (2026-06-13)


### Features

* **zfs_replication:** opt-in syncoid-based standby replication to an intermittent node ([#280](https://github.com/dryvist/ansible-proxmox/issues/280)) ([0c067df](https://github.com/dryvist/ansible-proxmox/commit/0c067df2dd2304ce4f9b31ac28b20dbd1bf07f18))

## [1.27.2](https://github.com/dryvist/ansible-proxmox/compare/v1.27.1...v1.27.2) (2026-06-13)


### Bug Fixes

* **media_lxc_features:** reconcile TUN passthrough like idmap (pmxcfs-safe) ([#279](https://github.com/dryvist/ansible-proxmox/issues/279)) ([501ed56](https://github.com/dryvist/ansible-proxmox/commit/501ed56f6a575fb695abeb6283fbe89bccee2347))

## [1.27.1](https://github.com/dryvist/ansible-proxmox/compare/v1.27.0...v1.27.1) (2026-06-13)


### Bug Fixes

* **inventory:** fail loud instead of silently using a stale cache ([#278](https://github.com/dryvist/ansible-proxmox/issues/278)) ([1257445](https://github.com/dryvist/ansible-proxmox/commit/1257445e43a3c996cabbca1f58acdca78ee5e3bf))

## [1.27.0](https://github.com/dryvist/ansible-proxmox/compare/v1.26.0...v1.27.0) (2026-06-12)


### Features

* **media_lxc_features:** map shared-data GID 13000 into unprivileged LXCs ([#276](https://github.com/dryvist/ansible-proxmox/issues/276)) ([0cd9016](https://github.com/dryvist/ansible-proxmox/commit/0cd9016d8040b89db8a66fc8d3900c748ebc2fc0))

## [1.26.0](https://github.com/dryvist/ansible-proxmox/compare/v1.25.0...v1.26.0) (2026-06-12)


### Features

* **pve_repositories:** ensure LXC CT templates present on every node ([#273](https://github.com/dryvist/ansible-proxmox/issues/273)) ([2f80875](https://github.com/dryvist/ansible-proxmox/commit/2f80875ed3cbe5108fc28a9a946431df0afb8c2a))

## [1.25.0](https://github.com/dryvist/ansible-proxmox/compare/v1.24.0...v1.25.0) (2026-06-12)


### Features

* **media:** single /bulk/data bind-mount + inventory-derived media guests for the pve2 rebuild ([#270](https://github.com/dryvist/ansible-proxmox/issues/270)) ([4bc6ac8](https://github.com/dryvist/ansible-proxmox/commit/4bc6ac8a525948ee70d57e853111f6c3bab89435))

## [1.24.0](https://github.com/dryvist/ansible-proxmox/compare/v1.23.0...v1.24.0) (2026-06-12)


### Features

* **inventory:** fetch S3 inventory natively via amazon.aws modules ([#266](https://github.com/dryvist/ansible-proxmox/issues/266)) ([76a9ecf](https://github.com/dryvist/ansible-proxmox/commit/76a9ecfd7f76d62ea400441b910190ba20c7f47a))


### Bug Fixes

* **inventory:** S3 resolver works under --check (tempfile has no path in check mode) ([#268](https://github.com/dryvist/ansible-proxmox/issues/268)) ([4381484](https://github.com/dryvist/ansible-proxmox/commit/438148464e9a6f5d162c6a81e308de5526ba4278))

## [1.23.0](https://github.com/dryvist/ansible-proxmox/compare/v1.22.0...v1.23.0) (2026-06-09)


### Features

* **databases:** generic ZFS database namespace + SQLite warm standby ([#263](https://github.com/dryvist/ansible-proxmox/issues/263)) ([05fc07d](https://github.com/dryvist/ansible-proxmox/commit/05fc07d50b1228a75e748450d3efc781fa5beace))

## [1.22.0](https://github.com/dryvist/ansible-proxmox/compare/v1.21.0...v1.22.0) (2026-06-07)


### Features

* **zfs:** rename node pools to tier-named bulk/fast (node-agnostic) ([#259](https://github.com/dryvist/ansible-proxmox/issues/259)) ([b455365](https://github.com/dryvist/ansible-proxmox/commit/b455365819822f36e8a3e72ed8f7d24d9898823a))

## [1.21.0](https://github.com/dryvist/ansible-proxmox/compare/v1.20.0...v1.21.0) (2026-06-07)


### Features

* **commissioning:** codify Proxmox node setup for fully-automated provisioning ([#257](https://github.com/dryvist/ansible-proxmox/issues/257)) ([67706c3](https://github.com/dryvist/ansible-proxmox/commit/67706c3431871da899a34ce7af9e8ff43f5db85a))

## [1.20.0](https://github.com/dryvist/ansible-proxmox/compare/v1.19.0...v1.20.0) (2026-06-07)


### Features

* **syncoid:** replicate Splunk VM disks to pve3 hdd3 (DR leg) ([#255](https://github.com/dryvist/ansible-proxmox/issues/255)) ([b4816a5](https://github.com/dryvist/ansible-proxmox/commit/b4816a53f77cd19eccf3efd23659e517009ad9ce))

## [1.19.0](https://github.com/dryvist/ansible-proxmox/compare/v1.18.0...v1.19.0) (2026-06-06)


### Features

* **node_auto_poweroff:** nightly graceful self-power-off via systemd timer ([#251](https://github.com/dryvist/ansible-proxmox/issues/251)) ([c62cad4](https://github.com/dryvist/ansible-proxmox/commit/c62cad40b073d1834f7887a7186aa79fa3838e11))

## [1.18.0](https://github.com/dryvist/ansible-proxmox/compare/v1.17.0...v1.18.0) (2026-06-04)


### Features

* **idrac_power:** generic IPMI power role + site.yml auto-cycle ([5d8c4b4](https://github.com/dryvist/ansible-proxmox/commit/5d8c4b485913673950f8c195cd06a5c1d5134b4c))

## [1.17.0](https://github.com/dryvist/ansible-proxmox/compare/v1.16.2...v1.17.0) (2026-06-04)


### Features

* **replication:** codify Splunk VM 200 sanoid+syncoid protection ([#244](https://github.com/dryvist/ansible-proxmox/issues/244)) ([64ad255](https://github.com/dryvist/ansible-proxmox/commit/64ad2554ed77bf2c947583baff65c01c1e5d05e8))

## [1.16.2](https://github.com/dryvist/ansible-proxmox/compare/v1.16.1...v1.16.2) (2026-06-04)


### Bug Fixes

* **zfs_pools:** handle datasets with no quota (null) ([#245](https://github.com/dryvist/ansible-proxmox/issues/245)) ([f949a31](https://github.com/dryvist/ansible-proxmox/commit/f949a315b629a4e4be3b4c317e30113c606fdc73))

## [1.16.1](https://github.com/dryvist/ansible-proxmox/compare/v1.16.0...v1.16.1) (2026-06-04)


### Bug Fixes

* **cluster_ssh_trust:** correct non-idempotent changed_when ([#242](https://github.com/dryvist/ansible-proxmox/issues/242)) ([fabe94e](https://github.com/dryvist/ansible-proxmox/commit/fabe94e615f00fdda657ee1c735877c44e1d998d))

## [1.16.0](https://github.com/dryvist/ansible-proxmox/compare/v1.15.0...v1.16.0) (2026-06-04)


### Features

* adopt nix-devenv ansible pre-commit profile ([#213](https://github.com/dryvist/ansible-proxmox/issues/213)) ([f988bc2](https://github.com/dryvist/ansible-proxmox/commit/f988bc2b9d2050e999629e6530a616a28aafb7b2))

## [1.15.0](https://github.com/dryvist/ansible-proxmox/compare/v1.14.0...v1.15.0) (2026-06-04)


### Features

* **cluster_ssh_trust:** automate inter-node SSH known_hosts trust ([#238](https://github.com/dryvist/ansible-proxmox/issues/238)) ([127afc4](https://github.com/dryvist/ansible-proxmox/commit/127afc4fa236a748f2f1bfac42d116f204833487))

## [1.14.0](https://github.com/dryvist/ansible-proxmox/compare/v1.13.0...v1.14.0) (2026-06-04)


### Features

* **nas_storage:** macOS/Time Machine/Infuse SMB support ([#234](https://github.com/dryvist/ansible-proxmox/issues/234)) ([1369611](https://github.com/dryvist/ansible-proxmox/commit/1369611006f2fb4299424d293d3ffe25f1535c52))

## [1.13.0](https://github.com/dryvist/ansible-proxmox/compare/v1.12.0...v1.13.0) (2026-06-04)


### Features

* **syncoid:** cross-node ZFS replication role (layer 2) ([#235](https://github.com/dryvist/ansible-proxmox/issues/235)) ([b151c74](https://github.com/dryvist/ansible-proxmox/commit/b151c74158df216ff5848bd5d5817e8faae327ee))

## [1.12.0](https://github.com/dryvist/ansible-proxmox/compare/v1.11.0...v1.12.0) (2026-06-04)


### Features

* **sanoid:** ZFS snapshot retention role (layer-1 protection) ([#231](https://github.com/dryvist/ansible-proxmox/issues/231)) ([0133af3](https://github.com/dryvist/ansible-proxmox/commit/0133af3d2ba17bccf4995c9f4ac8223e0e3ffcaf))

## [1.11.0](https://github.com/dryvist/ansible-proxmox/compare/v1.10.0...v1.11.0) (2026-06-04)


### Features

* **proxmox_monitoring:** ZFS pool capacity alerts via ntfy ([#230](https://github.com/dryvist/ansible-proxmox/issues/230)) ([a32a38d](https://github.com/dryvist/ansible-proxmox/commit/a32a38d301b5c1ccac2db6280ddc4e0b18b346a2))

## [1.10.0](https://github.com/dryvist/ansible-proxmox/compare/v1.9.1...v1.10.0) (2026-06-04)


### Features

* **zfs_pools:** idempotent per-dataset ZFS properties ([#228](https://github.com/dryvist/ansible-proxmox/issues/228)) ([71107a8](https://github.com/dryvist/ansible-proxmox/commit/71107a8686d1fcca41df9ccdfd643fee51b1e6f5))

## [1.9.1](https://github.com/dryvist/ansible-proxmox/compare/v1.9.0...v1.9.1) (2026-06-03)


### Bug Fixes

* **lxc_gpu_features:** idempotent GPU passthrough via lineinfile ([00571ac](https://github.com/dryvist/ansible-proxmox/commit/00571acb7f2ae0444fa0f33b6ee3094d9aa5d1bf))

## [1.9.0](https://github.com/dryvist/ansible-proxmox/compare/v1.8.0...v1.9.0) (2026-06-03)


### Features

* **lxc_gpu_features:** pass AMD RX 6800 into hermes-infer LXC ([f8f958a](https://github.com/dryvist/ansible-proxmox/commit/f8f958a531e57600bc88dbbaa1f6d5a492836dd7))

## [1.8.0](https://github.com/dryvist/ansible-proxmox/compare/v1.7.2...v1.8.0) (2026-06-01)


### Features

* **idrac_kiosk:** add pve kiosk showing both iDRAC consoles ([#205](https://github.com/dryvist/ansible-proxmox/issues/205)) ([ea111d4](https://github.com/dryvist/ansible-proxmox/commit/ea111d41dc5549026be8ae1095d41d546f79bf2f))
* **media_lxc_features:** apply root-only LXC features (bind-mounts, keyctl, /dev/net/tun) as root ([#215](https://github.com/dryvist/ansible-proxmox/issues/215)) ([52c456f](https://github.com/dryvist/ansible-proxmox/commit/52c456f62fb4332c77546e829e43491566b55d62))
* **playbooks:** add PVE point-upgrade play (snapshot + repos + upgrade) ([#208](https://github.com/dryvist/ansible-proxmox/issues/208)) ([9ea8e75](https://github.com/dryvist/ansible-proxmox/commit/9ea8e757e0c479737966405421ce460822ba76d5))
* **pve_cluster:** add pve3 as cluster member, decoupled from storage ([#217](https://github.com/dryvist/ansible-proxmox/issues/217)) ([af87178](https://github.com/dryvist/ansible-proxmox/commit/af87178cd0879dbd4905b90df2bedd4edbd88957))
* **pve_cluster:** idempotent cluster formation + multinode inventory ([#211](https://github.com/dryvist/ansible-proxmox/issues/211)) ([3314e22](https://github.com/dryvist/ansible-proxmox/commit/3314e2253bede63314ec087eb8ba6837856b446f))
* **zfs_pools:** codify per-node ZFS storage from terraform node_storage ([#206](https://github.com/dryvist/ansible-proxmox/issues/206)) ([eb0f3ed](https://github.com/dryvist/ansible-proxmox/commit/eb0f3ed0a54c0246ed3c02fbfeaa53a795a0ba9e))


### Bug Fixes

* **ci:** repoint release-please caller to org-native reusable workflow ([#218](https://github.com/dryvist/ansible-proxmox/issues/218)) ([09e40a2](https://github.com/dryvist/ansible-proxmox/commit/09e40a2f9ff6239c48bee98896b7c1bf212391be))
* **ci:** retarget reusable-workflow uses: refs to current org homes ([#207](https://github.com/dryvist/ansible-proxmox/issues/207)) ([999e116](https://github.com/dryvist/ansible-proxmox/commit/999e1160043279cdae84735ae6893a901c4d660e))
* **tests:** align inventory_load test with pve→pve1 rename ([6e03789](https://github.com/dryvist/ansible-proxmox/commit/6e03789ff9e13fa41a0f120a2f7f1dd580dac495))

## [1.7.2](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.7.1...v1.7.2) (2026-05-23)


### Bug Fixes

* **pre-commit:** exclude release-please CHANGELOG.md from markdownlint (closes [#200](https://github.com/JacobPEvans/ansible-proxmox/issues/200)) ([#201](https://github.com/JacobPEvans/ansible-proxmox/issues/201)) ([f09094c](https://github.com/JacobPEvans/ansible-proxmox/commit/f09094c3e706291d563b518eec2f30e89818e8bf))

## [1.7.1](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.7.0...v1.7.1) (2026-05-22)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#195](https://github.com/JacobPEvans/ansible-proxmox/issues/195)) ([c51242b](https://github.com/JacobPEvans/ansible-proxmox/commit/c51242b1f40e6d499d18e08c7b0a39dc9daecf85))

## [1.7.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.6.2...v1.7.0) (2026-05-20)


### Features

* **playbooks:** add PowerEdge commissioning play for PVE 9 cluster join ([#192](https://github.com/JacobPEvans/ansible-proxmox/issues/192)) ([aa594a1](https://github.com/JacobPEvans/ansible-proxmox/commit/aa594a1a5609aa7dabf9820823744f8043f87a8d))

## [1.6.2](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.6.1...v1.6.2) (2026-05-18)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#189](https://github.com/JacobPEvans/ansible-proxmox/issues/189)) ([d94a129](https://github.com/JacobPEvans/ansible-proxmox/commit/d94a12937299918ba39b51ebc1e483b6dc148fe2))

## [1.6.1](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.6.0...v1.6.1) (2026-05-15)


### Bug Fixes

* **ntp:** role hardening from downstream review feedback ([#186](https://github.com/JacobPEvans/ansible-proxmox/issues/186)) ([0f8b73a](https://github.com/JacobPEvans/ansible-proxmox/commit/0f8b73a4fd9f23fbe092417caabea798f7688647))

## [1.6.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.11...v1.6.0) (2026-05-14)


### Features

* **ntp:** add server mode and wire role into proxmox play ([#182](https://github.com/JacobPEvans/ansible-proxmox/issues/182)) ([2a96f23](https://github.com/JacobPEvans/ansible-proxmox/commit/2a96f2377cac96e252994a3ae9d6da37b4e4f381)), closes [#179](https://github.com/JacobPEvans/ansible-proxmox/issues/179)

## [1.5.11](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.10...v1.5.11) (2026-05-14)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#180](https://github.com/JacobPEvans/ansible-proxmox/issues/180)) ([1ebc217](https://github.com/JacobPEvans/ansible-proxmox/commit/1ebc217b100e6958da6c504d2ab1ae5c25a3eb9c))

## [1.5.10](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.9...v1.5.10) (2026-05-11)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#175](https://github.com/JacobPEvans/ansible-proxmox/issues/175)) ([306c514](https://github.com/JacobPEvans/ansible-proxmox/commit/306c5142202b08a690f94a3f7f2186b41ef63867))

## [1.5.9](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.8...v1.5.9) (2026-05-07)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins
  ([#171](https://github.com/JacobPEvans/ansible-proxmox/issues/171))
  ([2dc3ebe](https://github.com/JacobPEvans/ansible-proxmox/commit/2dc3ebe8b08c083f61da399afb3265a11aabad26))

## [1.5.8](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.7...v1.5.8) (2026-05-03)

### Bug Fixes

* **ci:** remove deprecated app-id secret passthrough
  ([b9e86e3](https://github.com/JacobPEvans/ansible-proxmox/commit/b9e86e3e4cf04b9880781104c3451ec49a56af35))

## [1.5.7](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.6...v1.5.7) (2026-05-03)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins
  ([#164](https://github.com/JacobPEvans/ansible-proxmox/issues/164))
  ([ebdcee3](https://github.com/JacobPEvans/ansible-proxmox/commit/ebdcee3cccb42c2a7a834d9993f05bf668bd279a))

## [1.5.6](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.5...v1.5.6) (2026-05-03)

### Bug Fixes

* **ci:** import shared health-audit config from ai-workflows
  ([#185](https://github.com/JacobPEvans/ansible-proxmox/issues/185))
  ([#159](https://github.com/JacobPEvans/ansible-proxmox/issues/159))
  ([b43d51f](https://github.com/JacobPEvans/ansible-proxmox/commit/b43d51f8aa36050e7cbc2105be953b79bbb7249e))

## [1.5.5](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.4...v1.5.5) (2026-04-29)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins
  ([#160](https://github.com/JacobPEvans/ansible-proxmox/issues/160))
  ([951448c](https://github.com/JacobPEvans/ansible-proxmox/commit/951448c9f1b35c6a27ef6f062230873cc35c0fd5))
* **nas_storage:** correct Jinja syntax error blocking Samba share validation
  ([#162](https://github.com/JacobPEvans/ansible-proxmox/issues/162))
  ([8e6db4f](https://github.com/JacobPEvans/ansible-proxmox/commit/8e6db4f5cc06b7d4d79af616cab2311bb5246d1a))

## [1.5.4](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.3...v1.5.4) (2026-04-26)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins
  ([bae16e0](https://github.com/JacobPEvans/ansible-proxmox/commit/bae16e0325aa963520aff33d87dff643aca0ddcf))

## [1.5.3](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.2...v1.5.3) (2026-04-25)

### Bug Fixes

* **ci:** move pip pins to requirements-ci.txt for Renovate tracking
  ([#143](https://github.com/JacobPEvans/ansible-proxmox/issues/143))
  ([e0463ca](https://github.com/JacobPEvans/ansible-proxmox/commit/e0463ca4dad8c839a73fc016a12fac48cb91febd))

## [1.5.2](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.1...v1.5.2) (2026-04-24)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins
  ([#139](https://github.com/JacobPEvans/ansible-proxmox/issues/139))
  ([cf122d4](https://github.com/JacobPEvans/ansible-proxmox/commit/cf122d4f390fcb907700b589acd98efad60dc3c7))

## [1.5.1](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.5.0...v1.5.1) (2026-04-21)

### Bug Fixes

* **ci:** add gh-aw-pin-refresh workflow and recompile lock files
  ([e9a45d3](https://github.com/JacobPEvans/ansible-proxmox/commit/e9a45d3c5260e8e5d5e7f9f75627fd852f55714d)),
  closes [#136](https://github.com/JacobPEvans/ansible-proxmox/issues/136)

## [1.5.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.4.2...v1.5.0) (2026-04-18)

### Features

* automate Samba NAS provisioning
  ([3e4e80f](https://github.com/JacobPEvans/ansible-proxmox/commit/3e4e80f8136b97a9324de5aaeb8bd3450acd982a))

## [1.4.2](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.4.1...v1.4.2) (2026-04-13)

### Bug Fixes

* add automation bots to AI Moderator skip-bots
  ([#125](https://github.com/JacobPEvans/ansible-proxmox/issues/125))
  ([72b8eb8](https://github.com/JacobPEvans/ansible-proxmox/commit/72b8eb86028191c08c8e87fe0b3f9327ae1d3760))

## [1.4.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.3.1...v1.4.0) (2026-04-12)

### Maintenance

* internal tooling updates

## [1.4.1](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.4.0...v1.4.1) (2026-04-13)

### Bug Fixes

* **gh-aw:** recompile agentic workflow lock files with v0.68.1
  ([5059278](https://github.com/JacobPEvans/ansible-proxmox/commit/50592788ff306b9d4204d816b8914c881eabb78d))

## [1.3.1](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.3.0...v1.3.1) (2026-04-11)

### Bug Fixes

* **nas_storage:** wrap testparm validate in sh -c
  ([#100](https://github.com/JacobPEvans/ansible-proxmox/issues/100))
  ([1b5b374](https://github.com/JacobPEvans/ansible-proxmox/commit/1b5b374d7410a97272156467083896808e236ffd))

## [1.3.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.2.5...v1.3.0) (2026-04-07)

### Features

* add AI merge gate and Copilot setup steps
  ([#98](https://github.com/JacobPEvans/ansible-proxmox/issues/98))
  ([4d00db0](https://github.com/JacobPEvans/ansible-proxmox/commit/4d00db0c5744b030ca8433d26c0e2c0f1a5665ea))

## [1.2.5](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.2.4...v1.2.5) (2026-04-06)

### Bug Fixes

* address AI review feedback on SSH key handling
  ([#96](https://github.com/JacobPEvans/ansible-proxmox/issues/96))
  ([3d6ccb6](https://github.com/JacobPEvans/ansible-proxmox/commit/3d6ccb6c63d66bda3009550f860738be3806cc14))

## [1.2.4](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.2.3...v1.2.4) (2026-04-04)

### Bug Fixes

* eliminate SSH key temp file — use ssh-agent or key path
  ([#91](https://github.com/JacobPEvans/ansible-proxmox/issues/91))
  ([1f740b9](https://github.com/JacobPEvans/ansible-proxmox/commit/1f740b973fad919a1a62e468fdf00a674abb3160))

## [1.2.3](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.2.2...v1.2.3) (2026-04-04)

### Bug Fixes

* remove claude-review workflow — replaced by Gemini + Copilot
  ([#93](https://github.com/JacobPEvans/ansible-proxmox/issues/93))
  ([403de64](https://github.com/JacobPEvans/ansible-proxmox/commit/403de64b1a6181952dd81a9e072c3bccc04199b1))

## [1.2.2](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.2.1...v1.2.2) (2026-03-30)

### Bug Fixes

* use nix-devenv ansible shell instead of local flake.nix
  ([#89](https://github.com/JacobPEvans/ansible-proxmox/issues/89))
  ([b65c99f](https://github.com/JacobPEvans/ansible-proxmox/commit/b65c99f267968619374bd9ee9c9b2071277fc26b))

## [1.2.1](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.2.0...v1.2.1) (2026-03-26)

### Bug Fixes

* add systemd restart policies for all native services
  ([#87](https://github.com/JacobPEvans/ansible-proxmox/issues/87))
  ([d731e44](https://github.com/JacobPEvans/ansible-proxmox/commit/d731e44c7332080479a14b85c179ac4461fc9292))

## [1.2.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.1.0...v1.2.0) (2026-03-25)

### Features

* add nas_storage role for Samba NAS provisioning on ZFS
  ([#78](https://github.com/JacobPEvans/ansible-proxmox/issues/78))
  ([79ab2fe](https://github.com/JacobPEvans/ansible-proxmox/commit/79ab2fe3da92d89db20fafbb6a734c2c3bb83bf6))

### Bug Fixes

* add release-please config for manifest mode
  ([cecbda8](https://github.com/JacobPEvans/ansible-proxmox/commit/cecbda87c100f69b06c3aa877593904231a6c718))
* **ci:** add pull-requests: write for release-please auto-approval
  ([#82](https://github.com/JacobPEvans/ansible-proxmox/issues/82))
  ([80eb5bf](https://github.com/JacobPEvans/ansible-proxmox/commit/80eb5bf5f67b5ca900c33a4dd9afca0f9b5c6cde))
* **ci:** implement Merge Gatekeeper pattern
  ([#79](https://github.com/JacobPEvans/ansible-proxmox/issues/79))
  ([d64ffd5](https://github.com/JacobPEvans/ansible-proxmox/commit/d64ffd531ae5ee05fb53dffae71f963615621c88))
* replace uv run with bare commands for Nix dev shell
  ([#85](https://github.com/JacobPEvans/ansible-proxmox/issues/85))
  ([805e015](https://github.com/JacobPEvans/ansible-proxmox/commit/805e015b093525e382e35dbf7d4b271cbba06249))
* sync release-please permissions, VERSION, and remove redundant config
  ([fa36f25](https://github.com/JacobPEvans/ansible-proxmox/commit/fa36f259703b113bf7e0d7a05ac5868f26e29d36))

## [1.1.0](https://github.com/JacobPEvans/ansible-proxmox/compare/v1.0.0...v1.1.0) (2026-03-11)

### Features

* add daily repo health audit agentic workflow
  ([#75](https://github.com/JacobPEvans/ansible-proxmox/issues/75))
  ([061bc4a](https://github.com/JacobPEvans/ansible-proxmox/commit/061bc4a6feff2ecb7f695086a8e9a65b8e1a0f64))
* add GitHub Copilot agentic workflows
  ([#56](https://github.com/JacobPEvans/ansible-proxmox/issues/56))
  ([677f02a](https://github.com/JacobPEvans/ansible-proxmox/commit/677f02a51fb056c0116b8b97f358857a803b3152))
* add per-repo devShell
  ([#54](https://github.com/JacobPEvans/ansible-proxmox/issues/54))
  ([aea563b](https://github.com/JacobPEvans/ansible-proxmox/commit/aea563be1b180d9efb4e194335a5e8f956d680fa))
* add proxmox_monitoring role for crash investigation
  ([#32](https://github.com/JacobPEvans/ansible-proxmox/issues/32))
  ([da6bc18](https://github.com/JacobPEvans/ansible-proxmox/commit/da6bc181b966cf39f98e87b72738b9ef9971fea3))
* add scheduled AI workflow callers
  ([#65](https://github.com/JacobPEvans/ansible-proxmox/issues/65))
  ([70ce9dd](https://github.com/JacobPEvans/ansible-proxmox/commit/70ce9dd6ddc3aea6ccf459a9fa8422555ca88666))
* crash diagnostics role with kdump and kernel panic settings
  ([#31](https://github.com/JacobPEvans/ansible-proxmox/issues/31))
  ([d9dcb5f](https://github.com/JacobPEvans/ansible-proxmox/commit/d9dcb5fa09164ace9f76731f7543fe16d3e231d6))
* disable automatic triggers on Claude-executing workflows
  ([1e2be59](https://github.com/JacobPEvans/ansible-proxmox/commit/1e2be59c8801f631ca736d41001c78b98998d568))
* **kernel_tuning:** add C-state disable option for AMD stability
  ([#38](https://github.com/JacobPEvans/ansible-proxmox/issues/38))
  ([b1c2a09](https://github.com/JacobPEvans/ansible-proxmox/commit/b1c2a09dd0a160d3a3896bfd255e1c26ddb25291))
* **kernel_tuning:** add Proxmox boot params for AMD Zen1 stability
  ([#36](https://github.com/JacobPEvans/ansible-proxmox/issues/36))
  ([43de2de](https://github.com/JacobPEvans/ansible-proxmox/commit/43de2de45b9b3258310cda02d2433bf74c625704))
* **lxc:** add lxc_features role to manage container features as code
  ([#51](https://github.com/JacobPEvans/ansible-proxmox/issues/51))
  ([a9c4ee7](https://github.com/JacobPEvans/ansible-proxmox/commit/a9c4ee720576d22c6ac50932cceeec2afcadee09))
* **monitoring:** add MCE/EDAC hardware error detection
  ([#34](https://github.com/JacobPEvans/ansible-proxmox/issues/34))
  ([e67d0ce](https://github.com/JacobPEvans/ansible-proxmox/commit/e67d0ce06a9f8c9ea45aa20ade4da5ae5bb9d207))
* **renovate:** extend shared preset, remove duplicated rules
  ([ffc73cc](https://github.com/JacobPEvans/ansible-proxmox/commit/ffc73cc1328a59501c3114bcc3231db85a8f6324))

### Bug Fixes

* change .docs symlink to relative path
  ([#40](https://github.com/JacobPEvans/ansible-proxmox/issues/40))
  ([a78c87d](https://github.com/JacobPEvans/ansible-proxmox/commit/a78c87d3cf938e8255ac2e0e9b7a8f20a891cc37))
* **kernel_tuning:** re-enable SMT in boot parameters
  ([#41](https://github.com/JacobPEvans/ansible-proxmox/issues/41))
  ([8cb11b7](https://github.com/JacobPEvans/ansible-proxmox/commit/8cb11b73edb799e806524f61635451ec70068f2d))
* **kernel_tuning:** support both UEFI and Legacy BIOS boot methods
  ([#37](https://github.com/JacobPEvans/ansible-proxmox/issues/37))
  ([1ede20e](https://github.com/JacobPEvans/ansible-proxmox/commit/1ede20e8ef6f1e5aa49cb5dfd93cac9244e8183d))

## [Unreleased]

## [1.0.0] - 2025-01-12

### Added

* Initial repository structure
* Role: `common` - Base packages and SSH configuration
* Role: `zfs_swap` - ZFS ZVOL swap configuration (96 GB default)
* Role: `kernel_tuning` - Sysctl settings for NVMe and memory management
* Role: `ulimits` - System-wide file descriptor and process limits
* Role: `crash_diagnostics` - Kernel crash diagnostics and hardware error monitoring
* Role: `proxmox_monitoring` - System monitoring (sysstat, atop, crash-monitor, healthchecks.io)
* Role: `lxc_features` - LXC container feature flags (fuse, nesting, keyctl)
* GitHub Actions workflow for ansible-lint
* GitHub Actions workflow for Molecule tests
* Molecule test configuration for role validation
* Renovate configuration for automated dependency updates
* Pre-commit hooks configuration

[Unreleased]: https://github.com/JacobPEvans/ansible-proxmox/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/JacobPEvans/ansible-proxmox/releases/tag/v1.0.0
