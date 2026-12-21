# Changelog

## [0.4.0](https://github.com/hydra-genetics/fusions/compare/v0.3.2...v0.4.0) (2026-12-21)


### Features

* optional TargetBed for juli_call, built from COSMIC fusion genes by juli_target_bed ([04b2570](https://github.com/hydra-genetics/fusions/commit/04b2570c4fa81845d71554926bc6671e6c738fff))
* possibility to call Juli dna fusions with bed file ([1014b01](https://github.com/hydra-genetics/fusions/commit/1014b016b463583fcd9097a873e0d1794d39e48a))


### Bug Fixes

* allow chromosome names without chr prefix and fail on an empty juli target bed ([9db3fa5](https://github.com/hydra-genetics/fusions/commit/9db3fa54365ec63157cbd0ea0f18224157ca092f))

## [0.3.2](https://github.com/hydra-genetics/fusions/compare/v0.3.1...v0.3.2) (2026-04-15)


### Bug Fixes

* added params extra to shell ([af41ada](https://github.com/hydra-genetics/fusions/commit/af41adaa741c954d59417a04192bc66611165915))
* integration will only be triggered manually ([a899018](https://github.com/hydra-genetics/fusions/commit/a899018d3804ec9748014f9cf5c45d5a6a77c62f))
* integration will only be triggered manually ([f249c0b](https://github.com/hydra-genetics/fusions/commit/f249c0bd03a5359b2c5f9f4d7803f68746bd72a7))
* need another commit ([2f9e88d](https://github.com/hydra-genetics/fusions/commit/2f9e88df33020a43c9d2ff99cc44b9f281b2780e))

## [0.3.0](https://www.github.com/hydra-genetics/fusions/compare/v0.2.2...v0.3.0) (2025-11-05)


### Features

* added ctat-splicing ([684417b](https://www.github.com/hydra-genetics/fusions/commit/684417b6db851f2254110a0cebffe011bafbc4af))
* added filtering of ctat-splicing as well as documentation ([64851f6](https://www.github.com/hydra-genetics/fusions/commit/64851f69ca6cca72b9e7ad3c7643a794a1e9ba89))


### Bug Fixes

* added log and rm python from command ([632611c](https://www.github.com/hydra-genetics/fusions/commit/632611c9336b6092b4eec5ad411a2becb52712e3))
* **ctat_splicing:** added bai file as input ([1b19966](https://www.github.com/hydra-genetics/fusions/commit/1b19966b458fd09bd2e43d4ea44331578cb99834))
* fix temporary output copy command ([70746db](https://www.github.com/hydra-genetics/fusions/commit/70746db9fd6c351bed09da513cf4f57a7a234b5c))
* missing command parameter ([78be58a](https://www.github.com/hydra-genetics/fusions/commit/78be58a52381d4a99ba0933133b87e13ba7a45f5))
* path to python file in docker updated ([49468b6](https://www.github.com/hydra-genetics/fusions/commit/49468b6de758f7f9189e675f88015bdfa00288dc))
* updated ctat-splicing output to filtered tsv ([25e8d40](https://www.github.com/hydra-genetics/fusions/commit/25e8d40f95d644238175b2d8192e9ef97d2a886f))
* use correct logical separator ([ab5921b](https://www.github.com/hydra-genetics/fusions/commit/ab5921b61ed9cf9fb949ddbf1e856ef4bc386873))
* wildcards and testing ([93a9d52](https://www.github.com/hydra-genetics/fusions/commit/93a9d52cfb714954d31a53c6f2f6b327c544209a))


### Documentation

* Apply suggestions from code review ([b7b75e4](https://www.github.com/hydra-genetics/fusions/commit/b7b75e408ccc033cfc9f50624276dd104a47f01c))

### [0.2.2](https://www.github.com/hydra-genetics/fusions/compare/v0.2.1...v0.2.2) (2024-11-28)


### Bug Fixes

* **juli_filter:** correct parameter name ([2a2f2c7](https://www.github.com/hydra-genetics/fusions/commit/2a2f2c7cae7f057217875f4089abba30cc9455c0))

### [0.2.1](https://www.github.com/hydra-genetics/fusions/compare/v0.2.0...v0.2.1) (2024-11-18)


### Bug Fixes

* **filter_juli:** corrected scripts path ([70a8cfc](https://www.github.com/hydra-genetics/fusions/commit/70a8cfcbb3cde73a26eaf5e557fa72e64e16140d))

## [0.2.0](https://www.github.com/hydra-genetics/fusions/compare/v0.1.0...v0.2.0) (2024-11-14)


### Features

* added DNA fusion caller JuLI rules ([06aa8c7](https://www.github.com/hydra-genetics/fusions/commit/06aa8c74d437608b3927ebc1c70a2987a362bdcd))
* added fusion filtering ([db7aca7](https://www.github.com/hydra-genetics/fusions/commit/db7aca74f6ba5c44c7b81f3eb4c6434eca4229b7))
* remove time consuming default setting in fusioncatcher ([06c3475](https://www.github.com/hydra-genetics/fusions/commit/06c34752c52ca261910c767033d87da67e49772f))


### Bug Fixes

* correct common container ([7ee6059](https://www.github.com/hydra-genetics/fusions/commit/7ee605971bfb4f751af5a2cac296bd4f45e4b570))
* **juli_call:** command bugfix ([d83faf5](https://www.github.com/hydra-genetics/fusions/commit/d83faf5a8b1acbb467ac46d5de1a9973335aaa62))


### Documentation

* corrected path to hydra-genetics logo ([fc940a0](https://www.github.com/hydra-genetics/fusions/commit/fc940a00fcd0553db7902f582a6dc4c075b49e5e))
* **JuLI:** added documentation ([36f5005](https://www.github.com/hydra-genetics/fusions/commit/36f50057d568327725af225d5e4932704b9e856f))

## 0.1.0 (2023-11-10)


### Features

* Add arriba fusion caller ([2526e06](https://www.github.com/hydra-genetics/fusions/commit/2526e06d4c13d0772ac725e16e10b544a71d6447))
* add compatibility test ([1741fef](https://www.github.com/hydra-genetics/fusions/commit/1741fef10e1cc2b7c291188a2f764e068bb30a9c))
* added extra parameter ([ddd72fe](https://www.github.com/hydra-genetics/fusions/commit/ddd72fe91a9eb0afd5a60580da1faa57ad841f34))
* added fuseq_wes and filtering ([3362090](https://www.github.com/hydra-genetics/fusions/commit/336209085066ab5a55b4df335c4c5961e71fb1d1))
* added rule for drawing Arriba fusions ([d0267bd](https://www.github.com/hydra-genetics/fusions/commit/d0267bd9cacb0ddcad3e5bd6cd834ee97bb5f63b))
* added star-fusion ([f8ee474](https://www.github.com/hydra-genetics/fusions/commit/f8ee4743342d4fa1e9fa3de12f9be4dd64335da5))
* added threads ([d4e8476](https://www.github.com/hydra-genetics/fusions/commit/d4e84766db6bf88b810cafb88a410cfc601639a3))
* **ci:** add workflow for semantic commits ([a654493](https://www.github.com/hydra-genetics/fusions/commit/a6544932e2ccec2c5c4aab426e61af9d15f4e8bf))
* **ci:** pull-request template ([a80ddc3](https://www.github.com/hydra-genetics/fusions/commit/a80ddc3b00fe6f28ba764ac89c075c8beec78779))
* drop conda support and testing ([676db90](https://www.github.com/hydra-genetics/fusions/commit/676db90b75e439655a64e54442ca27da05c7b18f))
* filter fuseq_wes based on file with fp fusions ([c1d9693](https://www.github.com/hydra-genetics/fusions/commit/c1d9693024aaa3d7fc2dfa0a318a0c191db1d9ba))
* fusioncatcher ([df02e7b](https://www.github.com/hydra-genetics/fusions/commit/df02e7b5b7989005f4c15c23e6e4827125363697))
* make config.yaml location more flexible ([8cef602](https://www.github.com/hydra-genetics/fusions/commit/8cef6026c69273618623858dc9bf2f58438c48f2))
* make configfile/confgilefiles argument mandatory ([49f6ddb](https://www.github.com/hydra-genetics/fusions/commit/49f6ddb6f3455b3b21a61a7f159db46a8a655399))
* new arriba version ([35ed724](https://www.github.com/hydra-genetics/fusions/commit/35ed7242e09a84f747f689dabd4a4e8152ed3aa8))
* New rule: gene_fuse for DNA-fusions ([0405e74](https://www.github.com/hydra-genetics/fusions/commit/0405e7486539eae3d2d2ecd815d76f23e8f53de9))
* Rule for reporting only true fusions (hardfilter) ([15582e9](https://www.github.com/hydra-genetics/fusions/commit/15582e98e554eaa6b088177374f898f73d59ae10))
* Rule for reporting only true fusions (hardfilter) ([69a20d2](https://www.github.com/hydra-genetics/fusions/commit/69a20d2ba4cb6943ff13afb9317b446515760017))
* update snakemake version, allow range up to version 8 ([1872c52](https://www.github.com/hydra-genetics/fusions/commit/1872c520b3a00512ba30adcbc6e0600780105808))
* update snakemake-version ([51d2ce9](https://www.github.com/hydra-genetics/fusions/commit/51d2ce933e764419a15897e957b7e9e6f2df921f))
* update snakemake-version ([73c8593](https://www.github.com/hydra-genetics/fusions/commit/73c85934a81071fe0e110ca4f28fe3b9e8cab0da))


### Bug Fixes

* add missing file used by readthedocs ([ad33a78](https://www.github.com/hydra-genetics/fusions/commit/ad33a78a511e2d820c46862c2faae89b65bb12ac))
* added .bai file as input to arriba_draw_fusion ([14639e1](https://www.github.com/hydra-genetics/fusions/commit/14639e1cd671f56eab56ce1532357f545e2bd6ab))
* bugfix same fastq for both mates ([1a0445a](https://www.github.com/hydra-genetics/fusions/commit/1a0445aad779bdddf857be8c735d210c0b793cfc))
* change run column name to flowcell in units. ([1cfaf7f](https://www.github.com/hydra-genetics/fusions/commit/1cfaf7fe08f75f952d473845439d1441fadfdd62))
* **container:** added env file for fusioncatcher ([b0826cf](https://www.github.com/hydra-genetics/fusions/commit/b0826cf84ad25df63cf01222b334641f4ae062c1))
* extra param ([f21180d](https://www.github.com/hydra-genetics/fusions/commit/f21180de067d79f5432f10b4c339f60ad5b5a236))
* extra parameter ([4f1e30a](https://www.github.com/hydra-genetics/fusions/commit/4f1e30af7d06f080c2f1fe02d3e4f55edbf06d27))
* fake directory for starfusion dry run ([777e3d3](https://www.github.com/hydra-genetics/fusions/commit/777e3d3a7019db39bfbcd785f4dc85542009bb95))
* fix path to script ([1b0e67c](https://www.github.com/hydra-genetics/fusions/commit/1b0e67c005aec927e3d6de8ba43de541fca9d087))
* get on input files ([8daaf50](https://www.github.com/hydra-genetics/fusions/commit/8daaf50c609cd8035ac6ae24ed8b6e5622567844))
* input dir for R ([b3b71b4](https://www.github.com/hydra-genetics/fusions/commit/b3b71b49150f81dfd5a07cbacc658baa1ee290e0))
* input dir for R ([b53f788](https://www.github.com/hydra-genetics/fusions/commit/b53f788e026cc0ba5180d5691fe04e078b7454ec))
* log and benchmark files ([aa22e04](https://www.github.com/hydra-genetics/fusions/commit/aa22e0467a55767c3bd32e682caa8f7a16dbc4cd))
* make sure that snakemake doesn't remove all output folders ([b3b71b4](https://www.github.com/hydra-genetics/fusions/commit/b3b71b49150f81dfd5a07cbacc658baa1ee290e0))
* make sure that snakemake doesn't remove all output folders ([9c64d4e](https://www.github.com/hydra-genetics/fusions/commit/9c64d4e23de0069f4864eb2903526a5521b838de))
* missing comma ([864fb97](https://www.github.com/hydra-genetics/fusions/commit/864fb979a3918e8a5f980adff3f09a95791b123d))
* new config for star_fusion ([23bddf2](https://www.github.com/hydra-genetics/fusions/commit/23bddf29e6d349243c471c279b03760cbc436743))
* output dir for R ([d5c1375](https://www.github.com/hydra-genetics/fusions/commit/d5c1375d8d20d1f4f5e059ff3a23a7e061a15948))
* output file names ([7e5eb5a](https://www.github.com/hydra-genetics/fusions/commit/7e5eb5acbe4f27f0e00bdacf6cdacb095b9273b7))
* output file names ([1ba8d48](https://www.github.com/hydra-genetics/fusions/commit/1ba8d48f6ce483f6d29e8503a629a6dedd0c9946))
* output to file adapted to dicts ([f627281](https://www.github.com/hydra-genetics/fusions/commit/f62728161d5b2a631f18d268d883e414ff71394d))
* remove output files ([f852a2b](https://www.github.com/hydra-genetics/fusions/commit/f852a2b0d1fa4d500ed32968a61d1a4a3b46fa24))
* remove priority ([7433b54](https://www.github.com/hydra-genetics/fusions/commit/7433b54daf319f2ca42b8acf74735bcfc4fdf582))
* removed unnecessary install of mamba ([d10d913](https://www.github.com/hydra-genetics/fusions/commit/d10d91380528ced77a3ec9d350c635445ba9422e))
* reposition parantheses to include all flags ([4ef06c4](https://www.github.com/hydra-genetics/fusions/commit/4ef06c4ecc28daf359028d3c9eb217750131f662))
* set {} as default for config.get ([43fe26e](https://www.github.com/hydra-genetics/fusions/commit/43fe26e5fddfcbd8244dc880f1b14ef4228b0b54))
* update mkdocs rule plugin version to handle comments in rule ([489ef35](https://www.github.com/hydra-genetics/fusions/commit/489ef35dab3d5fa952fb920134fb970ab01a249c))
* update mkdocs_rule_plugin to handle comments ([dc17a18](https://www.github.com/hydra-genetics/fusions/commit/dc17a18e2dc23ed3bf6244a10c302b2a7cacfc38))
* updated requirements ([d73d20c](https://www.github.com/hydra-genetics/fusions/commit/d73d20c157a2f06625c5d481f189be8e927690c1))
* working docker ([1d65f97](https://www.github.com/hydra-genetics/fusions/commit/1d65f970217735cede37c4b0befa6af69df8ef4b))


### Documentation

* added all rtd for all remaining rules ([571f9e1](https://www.github.com/hydra-genetics/fusions/commit/571f9e151931d033f4ecd12bab5f5f398156748f))
* added rts up until fuseq_wes ([ac15d6d](https://www.github.com/hydra-genetics/fusions/commit/ac15d6df5f1e44fae684674577ba4179850158f1))
* update mkdocs rule plugin ([ef6b075](https://www.github.com/hydra-genetics/fusions/commit/ef6b075aaa5045e677bc1ddc9f9acd6299bed8f3))
* update pycodestyle link ([0a7458f](https://www.github.com/hydra-genetics/fusions/commit/0a7458f12af9bf9d07369055afa48f50212e991f))
* updated README ([302d365](https://www.github.com/hydra-genetics/fusions/commit/302d36588da57195896004f78eee6bdbde1b4be8))
