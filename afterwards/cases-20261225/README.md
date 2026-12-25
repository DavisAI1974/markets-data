# `afterwards/cases-20261225/`: THE CASES, THE PLAN TABLES AND THE PRICE TABLES, trade day 2023-10-17 (placed 2026-12-25, thirty-ninth session)

Made by Markets `tools/decider/research_cases.py` (session branch `35cfc17`; its check file 30 passed). PROVISIONAL AND GROSS: no order, fill, spread, fee
or slippage in any figure; each trade day its own. Under `afterwards/`: every table here is counted against what came after the tick; nothing here is
handed to a decider. Each part has its own READ-FIRST and table of columns.

- `A/`: one line a historic trade with what N-03, ST-01, ST-03 and ST-02 make of it (read by reviewer 920; the one research file, H-15 and H-10 CORRECTED).
- `plan/`: a lean found on one trade day tried on the others, each base in a form known at the tick, on LENGTH (read by reviewer 920; H-16).
- `price/`: the best bid's and the best ask's change after every kind of start (the stored program's starts, the moves' first and second steps, each of the
  32 rules, the hump starts). READ BY REVIEWER 992 (every line counted again from the stored rows: none differs). READ WITH S-18 OF THE ONE RESEARCH FILE:
  THESE TABLES COUNT FROM THE START TICK, whose stored best prices stand BEFORE the start trade's own effect, so the start's own step is in every figure; the
  slid results cannot guard the base `every start`; a bid table read alone can show the gap between bid and ask closing as if it were a direction; the humps
  that began on no trade have no line. The counts from the end of the start's own event, both quotes together, a fair guard and the overlap are the
  reviewer's own tables, in markets-data `paper-trading-20261123/reviews-20261124/run-992-files/`. To be made again from the event's end (N-20).

THE TABLES OF THE THREE TRADE DAYS TOGETHER are in this folder, under each part's `all-three-trade-days/`.

| file | bytes | sha256 |
|---|---|---|
| `afterwards/cases-20261225/A/research-cases-20231017.csv` | 1334401 | `93f9cec1d2f9270e63f75b1dc4632e2f2de0806f348af4f3c56bd93fe1138d6c` |
| `afterwards/cases-20261225/A/all-three-trade-days/research-cases-READ-FIRST.txt` | 887 | `770564ffeee3bb3340068f0d5fd841ecfc2f6360d0eb02049695a40ba7e613c1` |
| `afterwards/cases-20261225/A/all-three-trade-days/research-cases-columns.csv` | 4966 | `68421833aee323cf424dba992670572646832e76de6b0402f4c6d690a15904ae` |
| `afterwards/cases-20261225/A/all-three-trade-days/research-cases-n03-beside-st01.csv` | 28550 | `8ad0d7bf58999e4d799cb1469a22c9a599de29a6bc047748060ef64cf2e14a42` |
| `afterwards/cases-20261225/A/all-three-trade-days/research-cases-st02-quote-differs.csv` | 296 | `6d045eaca542f54d31f8ccf829a6c24e289d7fe24de5ba4a9ca4eada1e7b49d5` |
| `afterwards/cases-20261225/A/all-three-trade-days/research-cases-together.csv` | 37722 | `bbe0e1241920388c8074d2f4259c990f69ef776a0e1e3099ca8376d37407ea7a` |
| `afterwards/cases-20261225/plan/all-three-trade-days/research-cases-plan-READ-FIRST.txt` | 2213 | `458b99ef608bf2eadb8ed04e73dee4729b560aa3fa6f0a04d73df1d51b85346d` |
| `afterwards/cases-20261225/plan/all-three-trade-days/research-cases-plan-cells.csv` | 458108 | `e96e48a43d3024d15525c8cf34ab3edc8493813b303233a09a64a630935dc136` |
| `afterwards/cases-20261225/plan/all-three-trade-days/research-cases-plan-tape-speed.csv` | 436 | `164407c8d5548af396cac2e5fdcf5416ab70de2eae95fde19a09b3fcf1c4ae1b` |
| `afterwards/cases-20261225/plan/all-three-trade-days/research-cases-plan-would-take.csv` | 34446 | `6ccc8bee89d42d6864a784b0ba6d22bce4ae8915c3891692309692b7eafe8bce` |
| `afterwards/cases-20261225/price/research-cases-price-20231017.csv` | 997115 | `c9d4414359fdb5e674ca9c7eaacac39136dea8cd73f77d628c0a6a84c7e0d67d` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-price-READ-FIRST.txt` | 2470 | `7a5157c1dc98ea01c81bb6883c4caef0ca7df529c69c0aec342686e0a24dbc4d` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-price-columns.csv` | 17158 | `c6075ebd57bb5e3960b6bf4f4e3816bbcf8c3f4a3606e2e96fcf4d4a472a6022` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-price-pairs.csv` | 3739598 | `2d1166d33417ec63276cd3d3149fd3966a564ec3721329c5119cc51f42902681` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-price-would-take.csv` | 522717 | `3a5b090811b52952fcf590a29b7f0d44c375c16dca0556050559f561b1f770ae` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-READ-FIRST.txt` | 1234 | `13e850629fd2cc76c8b3d55404f38029a95f51b4df75f3af931b3d8aae9c83a8` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-columns-hump-start.csv` | 11015 | `fc178be563e51fcdb57ce9928dc1e7db4cecd041595803715ca36db0d6aa5b13` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-columns-move-first-step-move-second-step-rule-opening-hump-start.csv` | 48750 | `71016f088c97fdcd9db4ad3b0761a4e902db8e56bcb75dd6a9453c5d5550ad26` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-columns-move-first-step.csv` | 13072 | `0b21df0e48680575e49f7de31a6f46d0ed542f634793d1ecec01831d71165bee` |
| `afterwards/cases-20261225/price/research-cases-starts-hump-start-20231017.parquet` | 336767 | `8377a0f4974707d00ddfed31f8588fe1a9ad8c72466b2179ebd88669abae2935` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-hump-start-pairs.parquet` | 74967 | `72caf7f6452dbcf4d36d4d3fb9a6bab37906fc6b317e2b65d244e85f7dc1d742` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-hump-start-would-take.parquet` | 32359 | `eeb88eed3ce731c9ec85a68d70808de4e4f0ec99d326e112ba491ef176139096` |
| `afterwards/cases-20261225/price/research-cases-starts-move-first-step-20231017.parquet` | 4564061 | `9e791eea2ceda1eeb8bab0f5a94fcc0f481421a4b5ad8ac84e64bb6689487791` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-move-first-step-pairs.parquet` | 533900 | `e8d380a567f2a6f9d2bdef373efa561ea0eb0683f8fb6018f4272170911c62a2` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-move-first-step-would-take.parquet` | 117223 | `95132e4d001c63b4dc99d0f421b1493b4576d63245a1e48dbfbe99452a1769f0` |
| `afterwards/cases-20261225/price/research-cases-starts-move-second-step-20231017.parquet` | 1248552 | `7be34f62aa364e0a14a867627346d6ce58428808e78d9bd398f146c7fc753343` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-move-second-step-pairs.parquet` | 390465 | `380055446ebceffef4a57bdd9a8c17a42ddac146e6d8dca309bb598627726ef5` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-move-second-step-would-take.parquet` | 106547 | `dcef617ec03905dd6f8b99032a27869283453ed93c3c785644cdf14a6cfb8c48` |
| `afterwards/cases-20261225/price/research-cases-starts-rule-opening-20231017.parquet` | 5526040 | `df7cc60e8c39c9b013c0e6820bfe789a548f57a60df64d821176a7e29f98b915` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL01-pairs.parquet` | 96551 | `c9ea1ac2b2773ef1683b5d7241cf5641d9ef1185c1cfbf1bca0a8c398091bc84` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL01-would-take.parquet` | 44020 | `18f8576fd875c80626c1b5518c6c59af4e7f2eb506b4f8f2bf7932d4c8608f47` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL02-pairs.parquet` | 119124 | `1961572af065c8ebf04a0280279f03dd6b6680c1affcdff54494d4555b952eee` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL02-would-take.parquet` | 45519 | `58c7674141b917169b3b7e5b8bdf9750fc292f05ee1da5432bf5464ec9a7508e` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL03-pairs.parquet` | 206659 | `accf5ce9ee9a31a1527b9eda9f05cf500a5790ff0e4aa45cc8c84e608173d509` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL03-would-take.parquet` | 55074 | `8e832a712ecf2d1f77b896b530fd40c1e28f338a60d27e03fa21031afc02dd14` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL04-pairs.parquet` | 106513 | `65bb0cd4eaf3af2042fa31c3ea74e97b0e163be59480cc4208446e0ba6427bf6` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL04-would-take.parquet` | 49728 | `264d42b79b384d2d3fe652b2a4e06fec70bf0a58e8fbb88ce6035f281643b90c` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL05-pairs.parquet` | 62625 | `63910794281d4fc3200790e43e2ddbb8dd630ffbcac9ffef649113790e567926` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL05-would-take.parquet` | 42726 | `923aedacfea5c94ae6f321095372e896d071a5e9f371d06b6d23ecf2b9249003` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL06-pairs.parquet` | 218814 | `bdcd2aa924e70a1cc6c4ab19c54fa45adef8a246fa039dc7874b1138cd55b2b2` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL06-would-take.parquet` | 68496 | `181b430c4cd23936003de3ae0358a27c16fe832309bb387dd262eff49a6e61a8` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL07-pairs.parquet` | 35895 | `83fb548f1707bc8d339c3d37e386f8874f59379ae40df6c320094325c32e066b` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL07-would-take.parquet` | 27829 | `47b71a1eb66b8fddd2a162e2b2d1e5325774aa943321da08567ddfed3eb5ed49` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL08-pairs.parquet` | 66295 | `9886a61a7afd64b8de8a03a83d965fb8e46c93a5fed321bfb3312bc3b302610b` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL08-would-take.parquet` | 37271 | `ba8e5aed5da1e0036b51cad23839affd4c65889066f55800b55d3e0205f3f954` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL09-pairs.parquet` | 219135 | `9692991fdd6e0a872c5b75c5195e7d8146f24ce4716e3828a1acf600c7a6fddf` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL09-would-take.parquet` | 62225 | `4cc40707fbc9097afa0273c1b9a9490514d3b977841cc0d1bbf3cd03dcd555ef` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL10-pairs.parquet` | 69861 | `27aa7e9c0d5d7ac9fcb4230e077ecae38e188936883db348c323f1c1f07864ea` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL10-would-take.parquet` | 47509 | `81d0f420249e234b317f7f2310ca466c9806fadf51c28d35b9b260fc9f77453a` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL11-pairs.parquet` | 70289 | `5a40684e4f577c4b421df0e8b04d203d71b67fa86a61f1cfd24ad74f5e2b8a68` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL11-would-take.parquet` | 48617 | `e42b841cb7e0828d6ff9e1d246c68ad26a8aa4e07c15fe60b6caeceb3a7ad8c2` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL12-pairs.parquet` | 88114 | `a25264e4941d592ecc972dd68919f81609a7d04ad022db3b652984ba52de473f` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL12-would-take.parquet` | 42269 | `c67435478f2be2ef3b45adab15d8cb568840b019d101220c4f788a353e55e395` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL13-pairs.parquet` | 97394 | `0cf38daf587d31c08146eb3a347703d0c5daa9ff7ec595e1ea788eb1a302e21c` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL13-would-take.parquet` | 44907 | `ff2b5aa26d47b961ffd15dbc94ef22d6ca8d37272dd6a8e378ab149dda103f72` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL14-pairs.parquet` | 186120 | `d3ad9bb3296dbf277875e627b2810b93bb23eac8eee48cccb231abee7fbf2d1c` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL14-would-take.parquet` | 54310 | `e2f3057dfbffca634a1fa097f5000c7e70ea08f7e4f4f9c589698a22d5e6d7a1` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL15-pairs.parquet` | 212849 | `3f6637dd38a17f2534f8e4ab373842ace7396a8c69676b097c0b45db4f373475` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL15-would-take.parquet` | 67741 | `6cd140b381c538ac4799aed23bf3b385ed97fd5bf7788d556e2cf4b78abcf904` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL16-pairs.parquet` | 121219 | `f10ab96b9b44f9e37a68044586dfeb1e6737331674919f93d36a518d02df7b51` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL16-would-take.parquet` | 49880 | `5174a8b155c9060f5c6e0b86b3db9ed77d0d0fba5b127931db6c9ec85b92090b` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL17-pairs.parquet` | 129183 | `9708ddc37ac6d23f9174e91152de8fb3f073202633181b98fd7b5ba8dded9cb7` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CL17-would-take.parquet` | 52117 | `17f50f530b02f6e3ad537f8d9a095eee1415bf4da4303650609281ecd5f21097` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX01-pairs.parquet` | 20754 | `2895ac75c4756169242e1b849e4ee8f88c452870db1e0b0088c98e92cc1b62c0` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX01-would-take.parquet` | 18337 | `f56014494dcfea45cf9e545fd32bba795248a98a3482ad29f3a50510e16b1041` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX02-pairs.parquet` | 19921 | `4ffb1de6eb637fbb2aacb12b24b7b358e36638d5ccda2aec2641250c6d25b762` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX02-would-take.parquet` | 18775 | `77bb3b0ab4c4481e70f969abb0c5a318a057dcf1d92385cbbd3e85cb2fa78e84` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX03-pairs.parquet` | 20052 | `78112b405534e8002a89e9ba297c44ac399eb29d41ab7cde1eae6a89960aa87b` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX03-would-take.parquet` | 17344 | `ad2c2a9b174d24b10cd6341701d9e25dbb9ead3adb51f422800f08314fbeded7` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX04-pairs.parquet` | 18569 | `dc6fc041d666b32fcf1d5a100ec3b8fa77e154d026091b77d1dc5571f2ee16d0` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX04-would-take.parquet` | 17960 | `df111564b392d9cc99bb76f933e3fbd585606f23f08313517f1e6ff0b86dc9a6` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX05-pairs.parquet` | 23391 | `9a3956e496decf68b5f607f0afaad1a251dcfe983d3be206639a2326e95b3f92` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX05-would-take.parquet` | 21132 | `0b84e86c4ddfd95bf244680c5c89907dde790c81ac9704340c151078499e5476` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX06-pairs.parquet` | 24601 | `a78d11c32ed7c363bea3d2b0ca217a19d34df1e88ad273e9474cea618715051b` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX06-would-take.parquet` | 20428 | `339363b6e7358d713f84e87d8550d8f56eaa980d0acb68fdea23f2e9c75ba19f` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX07-pairs.parquet` | 44855 | `2e39c2c8f7c134db6476dc215b103006e290be9b5734c5957a185b7527f09748` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX07-would-take.parquet` | 29581 | `493eb9eb99ab5257690b4cdbd0bad42c039fec1cac89f225a16c5fb308393ef5` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX08-pairs.parquet` | 47829 | `35c94aad31853cb27cbf1a38576de4d0d6ecc5b0917c4c726b1f92906c0675a1` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX08-would-take.parquet` | 24228 | `948df27898e6bfba8e8013d57028b59ad9bc2048a5c3fe6f2453fac46d5e890d` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX09-pairs.parquet` | 25432 | `fe79aa02af0462ffb299bb72186cbfed15a7485bd0f343d29ba366c95252c4aa` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX09-would-take.parquet` | 19356 | `348a03641fd8f1a64be63009eb0799f6f19723dedbab6efccccef240b80a229e` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX10-pairs.parquet` | 26790 | `6ac2a08829e98ed07bcfa3f528315a94f9ec014151d9cd429ca55cd0bf59418e` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX10-would-take.parquet` | 20858 | `27468f78f5846bd0b974022ad1cc2d1acefda20528708b2fcf026c545d6ed487` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX11-pairs.parquet` | 43254 | `1c7731d9250c31526604b2fa9a45d9daa43c85a786b1e8efb90fe8861de5ebb2` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX11-would-take.parquet` | 28916 | `4f2df6cc632de71e4cef9d41b52a7e20644ab66350d13b4033d4b4d9dbe38998` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX12-pairs.parquet` | 42791 | `2a4dadc94494c8cea7268ce3dcf3a00cd651498c5f15fce156272c4c4a459f0b` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX12-would-take.parquet` | 28969 | `2812a282aea6cb700c3ba4f27970c5d169eebf19a8ea0be5489e001a330f62e8` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX13-pairs.parquet` | 44844 | `008ac59fb6f0fd99af4aa543453f61136129ab6b8bc729da204a8d7ea66f7c74` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX13-would-take.parquet` | 29325 | `354617a213df1ed2a86952f5bac466c9f580741b097d5dc5813f96d3e9c4ce06` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX14-pairs.parquet` | 43962 | `e7950bccc5f3749b9dee54b077a435d0fea63818aa628435df4a875b7b16a069` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX14-would-take.parquet` | 29862 | `4e9a71b4bfc03474b434bbf2f5470c398b3fb179fdca98f366989ac4e967189c` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX15-pairs.parquet` | 21071 | `f21e41a67ee9aa5509c4b2be69199dd0363992506a833c195bd363d3296505e5` |
| `afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-rule-opening-CX15-would-take.parquet` | 15999 | `7a7299395ec1b735584f6b56fe9f31091e7e76f570af50ae6b37e5336f407a63` |
