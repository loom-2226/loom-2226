# Reproduce Step 5

Source commit: efba1a84d284abd5c6b5f631132c8ff01227d9c2. Run on PR 427 branch from the settlement folder. No environment changes; no replay.
Python executable used: /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python; Python 3.12.3; SQLite 3.45.1; Decimal context precision 80, flow quantum 1e-18, rounding ROUND_HALF_EVEN.
Third-party packages used: none. Existing VM package versions (not imported): {'numpy': '2.5.3', 'numba': '0.68.0', 'spiceypy': '6.0.3'}.

Commands in order (from repository root; use the existing VM Python executable):

1. sha256sum data/LOOM_2226.sqlite3
2. nohup /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/settlements.py run > simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/run.log 2>&1 & (wait until COMPLETE)
3. /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/settlements.py lookup A0 AMUN 2026
4. /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/test_settlements.py
5. sha256sum data/LOOM_2226.sqlite3

Elapsed derivation time: 13.936589 seconds, before manifest/report metadata. Each run's time is in its summary.json.

## Inputs

| Path | Bytes | SHA256 | Tracked at run |
|---|---:|---|---|
| simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/settings.json | 4869 | e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1 | False |
| simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/settlements.py | 38184 | 1a1a489a46b759843852faf74bb879cee4724ac62e593713b805842e0fef006b | False |
| simulation/offworld_mvp/build8/three_arm_stage1/settlement_layer_kt_20261227/test_settlements.py | 5972 | 1ffd4da74b742c56c4316dc7e353b19160152922199f463c2363b20cbc069cb5 | False |
| data/LOOM_2226.sqlite3 | 4882432 | e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/place_settings.json | 3821 | 67bf9c97002e81901b191867ef18740d494427bca8548fb3ff6c733f3f720108 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/RENDEZVOUS_V2_PAIRED_REPLAY_REPORT_TEST_ONLY.json | 18636 | ab986efbe35b049422b8936631b68b9adfd0710ff8bc912957464926a6cccf03 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/moon_price_precedence_kt_20261023/summary.json | 7265 | b3c2b5d62d3815eb74e969a0a9ac558215be34760e70419d19ca52c5277df476 | True |
| canon/current/LOOM_2226_Earth_Biosynthetic_Canon_Amendment_v2.4b.md | 5522 | 33a9302e8aabedc7214510bbe493a6770e8a4887dfb6913c582d585d6c18a47c | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/A0/targets.json | 418695 | e9b8ffae5bfc19a1890d0f463bc61b855ef6b056a9f079439b6d6e277d962e3f | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/A0/body_year_status.json | 3883567 | 0945d8d86d7bcd099e01d957f16fdc839e262d61df7007e26de6c920365e20f2 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/A0/inventory.json | 109276 | b9833506abe78e8fa2a3d79fdcc018f5897b3ad2ec2d0c1c3168b741cbecb7b2 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/A0/input_identity.json | 2322 | e7c2273358a27f672e3b8e5fab802913749799b7a2238b6c80b9de1118a21d24 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/A0/checks.json | 18513 | fe8905653433ffaa77408e39fa4e1cc69227224109c3d8bba17ee9cfc4639058 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/B/targets.json | 1652837 | db7f8c87d29e0daaf99cff36be81827ebfb5c6a15539169570d171e5a67f2d82 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/B/body_year_status.json | 3878137 | 35b525dca29c03d5f559534d6cd007efe85279ffef57afc92c68a44608aed3b4 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/B/inventory.json | 109276 | 13d7defc306b356fbcd6a0487e65d116a90851de2228418ab19acc2652161568 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/B/input_identity.json | 2344 | d2003c11f4a4790af529161d549f9d42be6b2708d6c93c7a5a8fe924474155a6 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/B/checks.json | 18513 | ad7020d7deddac3d5dcc0fbfccd25cf84df103947a43224f4a8773af9f8e2a26 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/C/targets.json | 6244899 | da4748f61e0fd823737f992aa06edcde4adef274af1f3c8e906b0485ab3c742d | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/C/body_year_status.json | 3858375 | a98d6bf4924a1f51558bc96af51f129dac10d0815e1c6e93d7f404dca9ec32ad | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/C/inventory.json | 110209 | 2bfe032cc7b21dbae50dce34bc06db9238d9eafa17ba683a367534a4af47b5d8 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/C/input_identity.json | 2345 | 4935186fa5a52965c06dc682f13644e9a975b1c60cdfc7415c895393586c8f3a | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/C/checks.json | 18513 | 29f6ac0c414c21b36affc406643375e036cb978eeb6979d12147f382a6de4667 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/E/targets.json | 3243152 | 043af507861ef6f3373fc5b1c61ada96a12cb127a8ea49aab99ebb30ba919d5f | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/E/body_year_status.json | 3871313 | 7dcf47a86349fe1e21983bec27646d019a92806c5587fb1209dbf7b8326f69d0 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/E/inventory.json | 110209 | 401c904708a35116256736842394fb1b33e25cad249697e0b2a7cfe4e197e531 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/E/input_identity.json | 2341 | 9b00170190d3f7c874aef6057ac76ee0e7c4ec302daf16e916c6dd82d9321bf3 | True |
| simulation/offworld_mvp/build8/three_arm_stage1/site_life_kt_20261227/E/checks.json | 18513 | b9b4a6299abf3845af8f2cbee5faeba60d91805eb07a4428265af1b838790ae2 | True |

Database is read-only and excluded from this commit. Any tracked=False source is explicitly listed above, including its size and hash; new code and settings become tracked in this commit.

## Outputs

| Path | Bytes | SHA256 | Raw committed |
|---|---:|---|---|
| A0/REPORT.md | 10911 | 83afd0782448e50cf78522dadae6936599bda8f87faf564fc50159e115983691 | True |
| A0/body_year.csv | 5685529 | a9ee8b3e8cede2fcf67ab47e25f5eb311c74f86c079198c607934cf530cda32a | True |
| A0/body_year.json | 7033631 | f698570277d8456c29ac9a6c98a9fe738a4d9f0ab794f981ca27dfbb466ef7dd | True |
| A0/canon_body.csv | 8702 | 4f237066ca3eebdb1ee226b8b8878c07b653ac6f0de3446efb4b6bc4781324e9 | True |
| A0/canon_system.csv | 1667 | 24c71c149b46dc232a12a90aba439f8c874ea0e4e134be812de9e9f380767fe9 | True |
| A0/identity.json | 3750 | ee4a7c448c2ac114119b17c3feafd5ea2a9265ddfb5eaefd6a87979aa4976d26 | True |
| A0/summary.json | 3097 | 71c17ae49f8ab7378990f5b42bb9abe6e7e97cb1e28c9120bb9ef43c5e0f49a9 | True |
| A0/yearly.csv | 24263 | 10c3ddf7f093554f80b5de563be5d36c5fec12b4dbf04e6981f96c9b02842a33 | True |
| B/REPORT.md | 10910 | 758e1e39a1b7a5bfef075fc915cd15acb064100621f212923614f2f41abdb730 | True |
| B/body_year.csv | 5681881 | 216c07943040211866bc3c8cf79963db2281772f9f56fcf2d3e04f9fe43cf978 | True |
| B/body_year.json | 7029731 | 66567d21437c5a034a8609962bee46dfa736bed94f556e9939dc44bce1e02db3 | True |
| B/canon_body.csv | 8700 | d613ed34bb84ab2d001ec4fc14146a4b0ba257c4bc03c6ff071b3e4998d3120e | True |
| B/canon_system.csv | 1667 | 0a33607ca57bf21ed831476b153565a48c39985f511ed52dec536c3187ffe88a | True |
| B/identity.json | 4774 | 30e535429098ab611b56bd11408aba85288b5ee2797cb465561cc7e3bb815d64 | True |
| B/summary.json | 3099 | b05fd05a8c2ac6e3c3726202ee55589fdabb4df9920c64ac0a3f20bde9fc2dda | True |
| B/yearly.csv | 24435 | df4796e579dec0a578a6e5799e84e4022d5a27f73ec54f9cfa31226f483b1414 | True |
| C/REPORT.md | 10970 | 72bb8f69ab6221e30963a73f3ed35c905aa9cf88a6861768e06719a5020653f8 | True |
| C/body_year.csv | 5656302 | 983fabe622a4bc30fba545860e19f28ba3b1266361bc4962cd92cead80e24d4d | True |
| C/body_year.json | 7003870 | a05d898cc155c8977d4c6c6b88148d930fd928fe590169745581db6f6160c01f | True |
| C/canon_body.csv | 8821 | a03571759f33954cec5960699ba6a538c2bfd44aeae8ef0d0f7494f2642cd1a6 | True |
| C/canon_system.csv | 1667 | 8df14b0bb0a65f133ffb37ca48f2fb9185e40c77ad77283c546b3cc321a4756e | True |
| C/identity.json | 5800 | d2dfa8eb98ac60676fdce8484e2ec650049f223a3d80dd3b0149ee54b03e27cc | True |
| C/summary.json | 3121 | 2ec1db4900fc5cf8fcadc40466e1ef25ca38b60d6d65b8dba0b0a42bb863f27c | True |
| C/yearly.csv | 24958 | 92e764b3d3256f20f28f017073afc6ab8b43db4942c80eba48264b0f09ce2f83 | True |
| C_base_birth_rate_double/REPORT.md | 11008 | 627e0e01a0a142260b569f4ffdba90cbbbb34ceda27ac589a983c6a59c2a6d4b | True |
| C_base_birth_rate_double/body_year.csv | 5657301 | 05cb5241a7712f375d38d9338c89e421e6aa0a078cca310e94114e140ca2741b | True |
| C_base_birth_rate_double/body_year.json | 7004892 | d0502dc9d7a5eea288b9f6316fc0a107bf8baf4967784ad3cf408cbc10eb0af8 | True |
| C_base_birth_rate_double/canon_body.csv | 8880 | f6fcb876a5f2ecc67917c81743b982e434421533fd307151edf95677ac550708 | True |
| C_base_birth_rate_double/canon_system.csv | 1667 | d521d11ebb769c2c25f6599f5927e628bc168d7119c53dac05d6a5f83bcd8f45 | True |
| C_base_birth_rate_double/identity.json | 5823 | e7f86f734ed5cd0dccae6f6d4e41d3b204922a0f463dc7bf1d0acedbccf2f5e0 | True |
| C_base_birth_rate_double/summary.json | 3229 | 176f580b99bde9c8e7c88d14382fd1980e031c484b4cffb6a37bde780d90bd94 | True |
| C_base_birth_rate_double/yearly.csv | 25553 | cf107ce48c2d5e2a256758a7f41d1ef7b8c9f57508f11274d7d4505d14d61e3e | True |
| C_base_birth_rate_half/REPORT.md | 10938 | 5bdb06e47769e843195c351b2e2b39af873f757bc6ecf7545d71ad83dc981632 | True |
| C_base_birth_rate_half/body_year.csv | 5572308 | 9216164bcd2ba8784e1441c708fb65b139bde796b3ecb7bae71ebf75c25fd6e8 | True |
| C_base_birth_rate_half/body_year.json | 6919897 | c30d7c5e3836b6df0507fa72b4171a28d6f7fc881649c5a9618ba6fe1e9aa636 | True |
| C_base_birth_rate_half/canon_body.csv | 8807 | 45047a8060cb797480b74f3cc427cca96fef4953794de03f3b6162106e44f9a1 | True |
| C_base_birth_rate_half/canon_system.csv | 1666 | 6f5be0fe231542bba3181ba820c00e7fe203e303fcaefcdd37da9ba5f2d3f2ea | True |
| C_base_birth_rate_half/identity.json | 5822 | 0932690d8a35350d407954bc7f83ec15c857739001d1de7f755850ca67739a13 | True |
| C_base_birth_rate_half/summary.json | 3200 | 19b39ee54b8b50737b8ac3002ca8a2721eca61828f7b7fdd5cd229fafe5482c5 | True |
| C_base_birth_rate_half/yearly.csv | 24617 | 7dc9f92eb1b33bed5ebfe7ce6510abc64b07867c7660fa87da0d3e1f4184afc4 | True |
| C_housing_capacity_per_capital_double/REPORT.md | 11010 | 36c5a2813d6672fd52e91ef0b76ca8ca59a0d71840bf94278351f1949a55ded5 | True |
| C_housing_capacity_per_capital_double/body_year.csv | 5665351 | 75705fe208607a18047ce5ad4c25e86f009b4bb6c63e290ce7f5c92c54887326 | True |
| C_housing_capacity_per_capital_double/body_year.json | 7012955 | 99ec65739732b08cf79583b2d6fa7e8ecd60da4844a616f411a12b8911986df8 | True |
| C_housing_capacity_per_capital_double/canon_body.csv | 8881 | f32d0fc8aa09034e3025d076a9d0b3c89e1055f6b2d9037cd5b521add57935b2 | True |
| C_housing_capacity_per_capital_double/canon_system.csv | 1668 | 03de6bfe322a3c2cc859469e3c7568437d9be54f9d9568cb2169bf18a47bd44a | True |
| C_housing_capacity_per_capital_double/identity.json | 5836 | cd94e9786ac943112ce9167e4cc11d9baf865a4b927b90e5716e2dde645f358a | True |
| C_housing_capacity_per_capital_double/summary.json | 3158 | 190c903b1c1295a2e7c79e77df3149240bf48f4c6b8a159413271f9f21c8fd50 | True |
| C_housing_capacity_per_capital_double/yearly.csv | 25151 | c7df6a6279e2fe5b0965d2f2b8f932af8d35d8bc8a11f515dee7825d7376953a | True |
| C_housing_capacity_per_capital_half/REPORT.md | 10988 | 540edaa93f94251ea13ff3e00d0d22d34f63a96c8e64bcd1f0dd13595d672e7d | True |
| C_housing_capacity_per_capital_half/body_year.csv | 5665166 | b48bee73fbc205c1a1b4bf10bda3fdc147869edecb2d94fcd935c47118d623a7 | True |
| C_housing_capacity_per_capital_half/body_year.json | 7012768 | 88a9fb54fbac3ec9504e6c57f239fb4e193f978bc29a54ddd4b2f48361f8a80a | True |
| C_housing_capacity_per_capital_half/canon_body.csv | 8870 | f686fbf05cd15843df0077b012b5797b92486a9807477fd929e62ecc6f8ad7d2 | True |
| C_housing_capacity_per_capital_half/canon_system.csv | 1664 | c85bfdbefa1a6f56f860baf5dd7e45898ecf8329b9fcf03dd616597e658c46f2 | True |
| C_housing_capacity_per_capital_half/identity.json | 5835 | b2c01acaa495ff84df93301ae4e3cd631e4d77eb5a116a57e7cbc82c4e23e241 | True |
| C_housing_capacity_per_capital_half/summary.json | 3155 | 92a7d6ba47ab169573e121bf934e70f3acc4d160ea868b22ce6e8b13dbd5450e | True |
| C_housing_capacity_per_capital_half/yearly.csv | 24857 | 209796b106a2091c1cecec7560b8c77346422c3a20b6bb19c95ed1619148fd11 | True |
| C_leaving_share_double/REPORT.md | 10918 | cb004dc34262c4673ce6fadb30cb19e31885793ae92924cd2f51cb6fc295938b | True |
| C_leaving_share_double/body_year.csv | 5654102 | 1dc257ceab1ef76471bd4c0ba4658728e15c5570dc58036177e454ea5d1e48b7 | True |
| C_leaving_share_double/body_year.json | 7001691 | cf3ca5f31c0684e19042697d55917a2802fed65d0af056232c957145f98a4cda | True |
| C_leaving_share_double/canon_body.csv | 8808 | 76b11e627400c66f214dbec86eb4332569de5096289cea90d8917f91f60b7fe0 | True |
| C_leaving_share_double/canon_system.csv | 1665 | d4b98412928023a37346cc6d4645f109532df20fd542ec6250e6a843708caaba | True |
| C_leaving_share_double/identity.json | 5821 | 45c02e4fc18b2f83583b4ba4b658e17951564462779855aa399a12af5c54a2b7 | True |
| C_leaving_share_double/summary.json | 3102 | c2c6ec9d45388e6959fbf49b58d52669b867d95b053a7290db1873666880453a | True |
| C_leaving_share_double/yearly.csv | 24870 | d2be156e2fc061e29c3091bf7ad9e544a58115a749ce6fb55765d6253096136c | True |
| C_leaving_share_half/REPORT.md | 11001 | 3efa7c02ed253f71e4de633073f0df6cf132e1bfa6d75a526f28ff766525d7e0 | True |
| C_leaving_share_half/body_year.csv | 5656976 | ba98091593470b1331b67bea15ce0dfe3c820ac10cae30471b3f4fc75c768fbf | True |
| C_leaving_share_half/body_year.json | 7004563 | 072a5a134819c272736a9b69428f9af54b807ab345cb78b523d2bf9fa21fc83a | True |
| C_leaving_share_half/canon_body.csv | 8881 | 72e5a48abe1466b6f83a291f29df6e9efdad715583ab65911de0cf9e08760314 | True |
| C_leaving_share_half/canon_system.csv | 1667 | c0bbc82f8f71a185d614b8136677a03ec5c8ec7d3bd83e88eaaf2721e606b9f2 | True |
| C_leaving_share_half/identity.json | 5820 | 0f4a75cc0392d81150aa1af97443c4962a024bf8d7ac41465877eed52918bc0f | True |
| C_leaving_share_half/summary.json | 3142 | de87ca97b4ad87bbe0e87174b7226fdc8ab409cbe2fedf95cba264bdf7e566d0 | True |
| C_leaving_share_half/yearly.csv | 25181 | c02e95337b6d10537f572abcd3808e6a14694d9c5bbe36ed0242b859219f55c3 | True |
| C_service_multiplier_double/REPORT.md | 11000 | af1017fee36be602f374d86f9819b27ab5e30af3eed3e62a167990eec94d8fe8 | True |
| C_service_multiplier_double/body_year.csv | 5609394 | 00f2d1d822292c5971e4dd1623e74637ee76c9bb05c58e9c7a39977f5a71a47b | True |
| C_service_multiplier_double/body_year.json | 6956988 | 670e2a892c3db802c29b62a8fd2700966338bccb026cda98e2f04edd896f280e | True |
| C_service_multiplier_double/canon_body.csv | 8882 | a44e48e7b4386d7d86be08fb31c7a524710cf9ab5a7c861ce097ad81046cb4dd | True |
| C_service_multiplier_double/canon_system.csv | 1667 | cfd990f015798aa002a99d6ffe2fcbae1484532736fc445bbb259ed8bd58866f | True |
| C_service_multiplier_double/identity.json | 5826 | 3e5012b23fcb8cd1b7e997344961387efb3a771479935a529a9f0f1c7ed06dd6 | True |
| C_service_multiplier_double/summary.json | 3148 | 58261842ec99e3d4454cffe64c0cec02e6205dc4ebc2f195db265b892c99cb3d | True |
| C_service_multiplier_double/yearly.csv | 25067 | c04861dd3637bf09f87088a38e73c2aa559162c58e201b08cf2dea2c5eb9cb33 | True |
| C_service_multiplier_half/REPORT.md | 10995 | e5d764c89d8f119d36b7e80f510401c9990fcfaa519a32c3b3ff6cad5eb3feca | True |
| C_service_multiplier_half/body_year.csv | 5671733 | e43b0c9d9947bd514f63037f32b58412b0a6626239f80578bdd07b5de08ae960 | True |
| C_service_multiplier_half/body_year.json | 7019325 | 13a22d88d40426f63f3164fa354f686f1c14107ebd568fa4bd47822e8076557a | True |
| C_service_multiplier_half/canon_body.csv | 8884 | 2be363cc62ec8292fdc4dcc9bcfa2be9952bc1bd2a4462fa23f3e68dc556eedc | True |
| C_service_multiplier_half/canon_system.csv | 1667 | c02887b5190d12009cc09b819c30b16bf91a4caaf7ebd9dd495b376355500b62 | True |
| C_service_multiplier_half/identity.json | 5825 | a7aeb234e0f0779e5c5c40388befd09cd0f0ff8dd58e547fe200f415845d4b03 | True |
| C_service_multiplier_half/summary.json | 3145 | 1d722cd5bef33b113298cb8f83dce07fe555b8a41829948dcc6aaef0af77b932 | True |
| C_service_multiplier_half/yearly.csv | 25039 | 4b2c4d882d37a845925dffcadc8e9e68d7f4d906c71dc9df82efaa2574ae1af4 | True |
| E/REPORT.md | 10937 | 61f510534f7c1323df7424b2d79fe11faae57e71d047f1f15f24b2b1a2feb11c | True |
| E/body_year.csv | 5673176 | c054e267663f40de780c69aba6e142fba4091edb22e52c6f587c33d3f476e94e | True |
| E/body_year.json | 7020944 | 99d5c5a32de4eb1773a7e97a9d6b57e4fe38279e29c80d979c55fc7ca68a07f8 | True |
| E/canon_body.csv | 8804 | 50579b54431f206205f233e0c78ea26b5ca73cefa8662ac2a25f61efc944a717 | True |
| E/canon_system.csv | 1665 | 366de9fd4c2f9685267837694dccfcc0c022a943dc958dab0302f3ff7389ffa8 | True |
| E/identity.json | 6826 | 558d3f81ae4f78ff48f2763807d558109cbf8b60e4a108bd1f550341e1523389 | True |
| E/summary.json | 3119 | 0d94bfc8525a2c6c88e898e5e6f8c9887c2ea97efdfb0e3684fa43abcb024199 | True |
| E/yearly.csv | 24639 | 8144d872e5e3fb606c85c598f009589e4cdb334813632af23a019c9ec0995dd4 | True |
| E_base_birth_rate_double/REPORT.md | 11009 | 98726f08c7f115d6a1f050e3d50595c31dc3b80bdc2152f94736d4789a64d748 | True |
| E_base_birth_rate_double/body_year.csv | 5675548 | 0d33ce48c9caffa7644699cfa9f88e8c59a56b6ae5e8fddfb67447d21c8f9bf8 | True |
| E_base_birth_rate_double/body_year.json | 7023339 | 115e8b8f03a9c0936bed670ed124147422bb2b1c2d57f31f5b2e0239015907e0 | True |
| E_base_birth_rate_double/canon_body.csv | 8819 | 93d5e53482532823fd2164618f6429ffb9787436824d5936f4b64f881ca388f8 | True |
| E_base_birth_rate_double/canon_system.csv | 1668 | 75bdc8aa781aeedad57a06dc7873f22938e747d2c8e77645f9e66722f895d0f7 | True |
| E_base_birth_rate_double/identity.json | 6849 | b3255e0c7bf9cf6214da3b3d24e6a05d6c57a743638a99429bb02294e4db852b | True |
| E_base_birth_rate_double/summary.json | 3229 | ec56be4939c3e465b5a510688a6505b89451f2646b51cf756ea30925cbfde960 | True |
| E_base_birth_rate_double/yearly.csv | 25332 | 8127148fe0df7dd41db24153d793e8ae70405f9f76fe6a72b86af28b4687b103 | True |
| E_base_birth_rate_half/REPORT.md | 10932 | dea7be2a25b71b10085d24db0a28dd99a4a38c6ac4d442cea7cfc4009c4cec5c | True |
| E_base_birth_rate_half/body_year.csv | 5628854 | 1b0462721341494558a97bb66a9568662aec65c80cd0321c0792c1f4de7efc90 | True |
| E_base_birth_rate_half/body_year.json | 6976643 | cd4cc5c0f1eefdaa8382c4da18007a6e63b390514f0d90a815f2181e27bd1cdc | True |
| E_base_birth_rate_half/canon_body.csv | 8808 | 5da3f5368ef694f578c681acd25397e6386c8bad3e772007c0d557409e35276c | True |
| E_base_birth_rate_half/canon_system.csv | 1665 | fa03b87c8bd84d030387536c26e952c5943f7947509fcb6f1146a71937b0eb66 | True |
| E_base_birth_rate_half/identity.json | 6848 | 5a7cb56b7a142ba2aab0d17d9c522caa917c4f62fb15311139e9f904f151ae21 | True |
| E_base_birth_rate_half/summary.json | 3198 | 501843e799a5df43cb63a555d66f5ee59bc9e0af2ab1066ee5c9837bbd6eea31 | True |
| E_base_birth_rate_half/yearly.csv | 24377 | 2abbb3646d9444e237e9f76fcf1469fb07310c51b035434c1f7b600959968d53 | True |
| E_housing_capacity_per_capital_double/REPORT.md | 10987 | be5371ae4d8d26cbb5606208014631d313b1f67ae1d13888cbc43b4ba618abb0 | True |
| E_housing_capacity_per_capital_double/body_year.csv | 5683263 | edc58a164b994fda196d69cf6b65121a9f44652453e704638da721ec1ad8f724 | True |
| E_housing_capacity_per_capital_double/body_year.json | 7031067 | bb0d0f4ffa343d88fab9247636f4472e6216bacea94b83aae4f5aac78a260715 | True |
| E_housing_capacity_per_capital_double/canon_body.csv | 8868 | 7039b75fbabd02e9b8d1e323c2b802fffd7a388429cd02bb3715b72f5cf55aac | True |
| E_housing_capacity_per_capital_double/canon_system.csv | 1663 | dfc07aad0888a5766dded96c7e30a14357c1db41a50f6660b691c9abb4c1eb81 | True |
| E_housing_capacity_per_capital_double/identity.json | 6862 | 729967ea2fa1d2404d9afa39fc028e81a473b4b4e312f7d8d14154d55de133cb | True |
| E_housing_capacity_per_capital_double/summary.json | 3157 | 4783c947e760816eda01f8e7aaaf07370509cd3779f734361780f17415725ddb | True |
| E_housing_capacity_per_capital_double/yearly.csv | 24727 | 1e4a131d070f6fa069f49b42f2e7b065535d0e82f208fc903741db9b5c39591d | True |
| E_housing_capacity_per_capital_half/REPORT.md | 10969 | b2730dc1bdc4a0dd54fd4abe57980da8ecad2b77c478c60088f6375cfb61242b | True |
| E_housing_capacity_per_capital_half/body_year.csv | 5681208 | a7c8e8a55f6476131d27729a00b5f0f35e0f09d7a04926747354c7d3973cea28 | True |
| E_housing_capacity_per_capital_half/body_year.json | 7029010 | a1fb8203c17055469be1a0b04918bc5ba183a6f6c34ba3e6fdc9e00c2ccbc8dc | True |
| E_housing_capacity_per_capital_half/canon_body.csv | 8805 | 551ef9aabdf80a607879eb65f084700853ca897c0f0e43a9a13e811c4e405aaa | True |
| E_housing_capacity_per_capital_half/canon_system.csv | 1666 | d2a3a302c6b3fa44712162b4cc5eaf34077ed3ec36497280f608111a5e5cdc89 | True |
| E_housing_capacity_per_capital_half/identity.json | 6861 | 5e0469b714f2db619c01651717946273613cc832ca7d7c579e461f12edb2143c | True |
| E_housing_capacity_per_capital_half/summary.json | 3154 | 1c3b638ccb8956ce03788145e2dbd1650ce984878a1b83fa9bd037d6dae9d4b7 | True |
| E_housing_capacity_per_capital_half/yearly.csv | 24575 | e1cdc508f275dd3fb82cff17266c203c2fe04df91dc74f5f7b44a48229b031d1 | True |
| E_leaving_share_double/REPORT.md | 10697 | 0cf20c195110cd358938274c2fa7ee5fbcb90c1bec21650a4bac88b4714f41ff | True |
| E_leaving_share_double/body_year.csv | 5670824 | 09e8d5bfdb1a461bb76c6bc443ffd1fb140697593d8d13ac8e0ec7d8947ad4f6 | True |
| E_leaving_share_double/body_year.json | 7018613 | 1f6968728a8c02fa563043112591b0b09c47cabcdac962f58ad3e82504fb2a8a | True |
| E_leaving_share_double/canon_body.csv | 8821 | 7fe2e34e0150cccb0c5c46e73543f92384230aaf6a9efeb6e5e14eb8986086bb | True |
| E_leaving_share_double/canon_system.csv | 1668 | 7a19058a8fba4bd55d5126bfa59e9276afdca53da67148af48a5b5ffe2f73fce | True |
| E_leaving_share_double/identity.json | 6847 | ac349efc6e1247a4e2b6e0e694ab7dfa25019761118e3cbc912f125037981aa0 | True |
| E_leaving_share_double/summary.json | 2877 | 4b402017e7b8c40ddc67f33bfba4982e8c7c840ea960cee095926337e807951f | True |
| E_leaving_share_double/yearly.csv | 24487 | 81694fff5e0eb2c1f876b17bde187a1e872414c8f002597d7b82e0fa0e32ca16 | True |
| E_leaving_share_half/REPORT.md | 11001 | e22114bfa4e3de5f0489a4f5057737683529cd5be6d40a80c92b93daa44dcd8c | True |
| E_leaving_share_half/body_year.csv | 5675272 | 4665d16502cbc82b9e24e6e7323660f7584156619b34530f8325cb449461c41a | True |
| E_leaving_share_half/body_year.json | 7023059 | a3e3b16c78da9db059308820651dcf2301f1ea67cf51c9fd1721267c070f4aab | True |
| E_leaving_share_half/canon_body.csv | 8881 | cbd6fe089992181475e124b92ba0f3fd5c6a363dd1abcfab1314186b8f3d1b01 | True |
| E_leaving_share_half/canon_system.csv | 1667 | 14cdb326c39fc88020ecd2b5550a935da585ae43ff63ec8a6ebe48f99191ff33 | True |
| E_leaving_share_half/identity.json | 6846 | 856266a26eba2de5a032326a18226222251f86303e7b69726e53622048e476b3 | True |
| E_leaving_share_half/summary.json | 3142 | 3b4506812480fe234a92bca4242081e92b6909620ed72fe74810d514b9294a09 | True |
| E_leaving_share_half/yearly.csv | 24713 | 8a61c084138e0b7d8015dedfe62d83702bba391631a93be4d25b4176f1726800 | True |
| E_service_multiplier_double/REPORT.md | 10967 | 0701a9ecd5fa51e16ae4b97ac50c4322ba6b4d8fc0073c47ebce1e076053554e | True |
| E_service_multiplier_double/body_year.csv | 5630722 | fcb95d0636aa2830460a69dd6a5d301fbf9e91cd1dea8e75d299f2fe49ecd5b1 | True |
| E_service_multiplier_double/body_year.json | 6978516 | 223c10336083c2c3e23edf93704b0b031d598ff7a7c3b453cba7e373eee0ccc2 | True |
| E_service_multiplier_double/canon_body.csv | 8866 | 5606d3b2f759e54bf8a2656629e03a09cd7d94ca28acdea4e0a6a4f71bd4883f | True |
| E_service_multiplier_double/canon_system.csv | 1663 | 2adc4becec568fc85984086ebbf2cc720a1557fa4611be438f8cdb56e281505a | True |
| E_service_multiplier_double/identity.json | 6852 | aae6ec66ff132aa0f83e968f8c81a1a4aa5338adfb4d4eb453cf39004934839b | True |
| E_service_multiplier_double/summary.json | 3146 | aa364ef728647bd9ae7ede5f94b0685c35e45ad1248694ada68fa464a238dc03 | True |
| E_service_multiplier_double/yearly.csv | 24587 | 87f9e0cd644b8a9cd26ab83b783ff1731e408cedf96688503da124488d234304 | True |
| E_service_multiplier_half/REPORT.md | 10958 | 19bb7bd2b8a599530be98862c03f7de80b09d27047e977a39b630c4bacb7fd3c | True |
| E_service_multiplier_half/body_year.csv | 5689594 | 7296effcc55025d22e02205ba6a7d145f03fa994c61a062856694c5ac14c9828 | True |
| E_service_multiplier_half/body_year.json | 7037386 | 8f2a680e6699b8cc792a1de59f0153b203da99defb1c54dc43fc6e2bb13c7b13 | True |
| E_service_multiplier_half/canon_body.csv | 8865 | 43a3a2ecde3d5cb73f64ad534bd8ca4bbd7f7b679e41c7368f3b44e59145815f | True |
| E_service_multiplier_half/canon_system.csv | 1665 | e020ab4a5fc4f1cb5891e2ff411516ea9054678a6e4cd016e2958d8b85d7589e | True |
| E_service_multiplier_half/identity.json | 6851 | cff79001f741f32916e880c990c2b1d5341a472093525d70a9281a04db78efeb | True |
| E_service_multiplier_half/summary.json | 3144 | 0654b6bd67da04f361651b726abaa73be8acf70f1b90874b340da4b26eed9577 | True |
| E_service_multiplier_half/yearly.csv | 24756 | f79deec0b46ae2d188deb78b9f79c1d9b5c1fa644d9e0d4e8865b57a1bcd94ee | True |
| RESULTS.md | 6180 | 2b30e622f6bb0feff306657955c76ad78d0fb532dfe6145a9c4e5a9849c9f51f | True |
| results.json | 70798 | e23e46ce9b03a1eb521dc2a0e222cdc939b754fbd51f6f805d97eacde4cac6d9 | True |
| sweeps.csv | 1393 | 5351c3c4ec3eaece590de531a8a0c1953e212d4a2e067d111df1b1486189c523 | True |
| yearly_totals.csv | 584005 | 8d1bea9cab2da3b844e14c39c43abb366fb5c0d7f8cb8a5023eb479cc70eed3f | True |

manifest.json also records the hash of this REPRODUCE.md; a manifest cannot include its own hash. Operational console logs are not required to reproduce the results and are not committed.
