# 附錄 H　定量資料驗算

[正文](full-text.md) · [English](../en/quantitative-audit.md) · 受審稿 [bf93f40](https://github.com/djchrisssssss/ufo-dynamics-reverse-engineering/tree/bf93f406b6d8cbd5f01c1e607a5a179de2059081/data/statistics) · 2026-12-14

前一版有 25 筆尚未重算，這次用公開輸入重算 14 筆，另 11 筆只能核對原文。加上原先重算的 15 筆，目前 40 筆現役紀錄中有 29 筆可重算、11 筆核對原文。撤回的 5 筆不列入。

「部分支持」的 12 筆都在先前重算的組別內。原文提供部分輸入，本文另行指定條件或外推。「已重算」表示能依所列步驟重現數字，無法據此確認事件或重做實驗。「僅核對原文」保留原始報值，另做的量級檢查不算重算。

以 Python 3 執行[驗算程式](../../scripts/science.py)，可對照[統計紀錄](../../data/statistics)中的取整值與單位。

### s02-001 · 尼米茲號情境的眾數

**5370 g** · 僅核對原文 · 支持

論文蒙地卡羅模擬的眾數為 5,370（+1,430/−820）g。另假設 D = 8,530 ± 90 m 與 T = 0.78 ± 0.08 s 為獨立常態變數。取 A = 4D/(g₀T²)、g₀ = 9.80665 m/s²，兩個時間根的機率密度各乘以 |T|/(2A)，再對 D 積分（±9σ 內取 512 個區間中點）。密度峰值約在 5,383.5 g，取整至十位為 5,380 g。此法無法還原原始抽樣或驗證雷達軌跡。

- [Knuth et al. (2019), Estimating Flight Characteristics of Anomalous Unidentified Aerial Vehicles, §2.4.1, Eq. (3), sampling paragraph and Fig. 3B](https://www.mdpi.com/1099-4300/21/10/939)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s02-002 · 持續加速度

**9 g** · 僅核對原文 · 支持

NASA 記載沿 x 軸持續承受 +9 g 時無法抬頭。這是特定負荷方向與持續條件下的表列效應。表中缺乏可推估一般耐受閾值的個別受試資料。

- [NASA OCHMO-TB-024, Acceleration, Rev B, p. 11, sustained x-axis effects table](https://www.nasa.gov/wp-content/uploads/2023/07/acceleration-technical-brief-ochmo.pdf#page=11)

### s02-003 · 撞擊試驗設定

**20 g** · 僅核對原文 · 支持

NASA 回顧列出 58 名志願者在有束縛及側向支撐下接受共 146 次衝擊試驗，峰值設定為 10、15、20、25 g。20 g 是試驗輸入條件。缺少個別加速度時序，無法重建脈衝或推論安全上限。

- [Lawrence et al., NASA/TM-2008-215198, pp. 5–6, summary of Stapp and Taylor (1964)](https://ntrs.nasa.gov/api/citations/20080018587/downloads/20080018587.pdf#page=9)

### s02-005 · MICROSCOPE 不確定度

**1 × 10⁻¹⁵** · 僅核對原文 · 支持

文獻報告無因次的 η(Ti,Pt) = [−1.5 ± 2.3（統計，1σ）± 1.5（系統）] × 10⁻¹⁵。10⁻¹⁵ 只表示精度量級。系統誤差項是上限，因此保留兩項誤差，未獨立擬合任務資料。

- [Touboul et al., MICROSCOPE Mission, final results, pp. 4–5, systematic errors and Eq. (5)](https://arxiv.org/pdf/2209.15487v1#page=5)

### s02-006 · 空氣中的音速

**343 m/s** · 已重算 · 支持

乾空氣視為理想氣體，考慮 20 °C（293.15 K）下的微小絕熱擾動。取 γ = 1.40、R = 8.31 J/(mol K)、M = 0.02897 kg/mol，得 √(γRT/M) ≈ 343.11 m/s，取整為 343 m/s。僅憑局部音速無法預測是否聽得到音爆。

- [OpenStax, University Physics Volume 1, §17.2, discussion after Table 17.1 and ideal-gas sound-speed example](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound)

### s02-007 · 再入時表面溫度

**1650 °C** · 已重算 · 支持

NASA 記載太空梭再入時外表面溫度最高可達 3,000 °F。僅重算單位換算，(3,000 − 32) × 5/9 ≈ 1,648.9 °C，取至十位為 1,650 °C。無法由此推得飛行熱模型或峰值時的速度。

- [NASA Kennedy Space Center, Space Shuttle thermal protection, FS-2000-06-29-KSC, p. 1](https://www3.nasa.gov/centers/kennedy/pdf/91372main_tps.pdf)

### s02-009 · 太陽邊緣的光偏折

**1.75 ″** · 已重算 · 支持

假設太陽為靜態球體並採弱場近似。依 IAU 標稱值取 b = 6.957 × 10⁸ m、GM = 1.3271244 × 10²⁰ m³/s²，另取 c = 299,792,458 m/s。一階偏折角 4GM/(c²b) 以弧度計，乘 648,000/π 得 1.75119″，取至小數第二位為 1.75″。此處只重算預測，未重新量測日食底片。

- [Dyson, Eddington and Davidson (1920), A determination of the deflection of light by the Sun’s gravitational field, pp. 331–332](https://w.astro.berkeley.edu/~kalas/labs/documents/dyson1920.pdf)
- [IAU 2015 Resolution B3, Solar Conversion Constants, nominal solar radius and mass parameter (PDF p. 3)](https://arxiv.org/pdf/1510.07674#page=3)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s02-010 · 水與空氣的密度比

**830** · 已重算 · 部分支持

20 °C 時 NIST 表列除氣水密度 0.998202 g/cm³，換算為 998.202 kg/m³，取 998 kg/m³。1 大氣壓下把乾空氣視為理想氣體，pM/(RT) = 101,325 Pa × 0.02897 kg/mol ÷ (8.31 J/(mol K) × 293.15 K) ≈ 1.20496 kg/m³。使用取近似後的密度，998/1.20 ≈ 831.67，取兩位有效數字為 830。比值取決於空氣模型。

- [NIST IR 6969, §9, Table 9.8, air-free water, 20 °C row, .0 column (PDF p. 10)](https://www.nist.gov/system/files/documents/2019/05/29/section-9-reference-tables-20190506.pdf#page=10)
- [OpenStax, University Physics Volume 1, §17.2, discussion after Table 17.1 and ideal-gas sound-speed example](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s02-011 · 動壓

**5 MPa** · 已重算 · 部分支持

NASA 提供 q = ρv²/2。本文分別假設兩種均勻流的流速為 100 m/s，取 s02-010 的近似密度。水中得 998 × 100²/2 = 4,990,000 Pa = 4.99 MPa ≈ 5 MPa，空氣中得 1.20 × 100²/2 = 6,000 Pa。等速下動壓比等於密度比。入水負荷還取決於幾何形狀與暫態效應。

- [NASA Glenn, Density Effects, dynamic pressure equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/density-effects/)
- [NIST IR 6969, §9, Table 9.8, air-free water, 20 °C row, .0 column (PDF p. 10)](https://www.nist.gov/system/files/documents/2019/05/29/section-9-reference-tables-20190506.pdf#page=10)
- [OpenStax, University Physics Volume 1, §17.2, discussion after Table 17.1 and ideal-gas sound-speed example](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound)

### s02-013 · 下降時間與加速度

**各時長的加速度（g）** · 已重算 · 部分支持

假設起訖靜止，前半程等加速，後半程等時等幅減速。前半程給出 d/2 = a(t/2)²/2，故 a/g₀ = 4d/(g₀t²)。固定 d = 8,530 m、g₀ = 9.80665 m/s²，歷時 0.78、1.0、1.5、2.0 s 時，各段加速度大小取整為 5,719、3,479、1,546、870 g。僅 0.78 s 為文獻提供的中心值，其餘為假設。帶正負號的全程平均為零，未量測乘員負荷。

- [Knuth et al. (2019), Estimating Flight Characteristics of Anomalous Unidentified Aerial Vehicles, §2.4.1, Eq. (3), sampling paragraph and Fig. 3B](https://www.mdpi.com/1099-4300/21/10/939)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s03-001 · 泡壁厚度上限

**1.2 × 10⁻³³ m** · 已重算 · 支持

採用線性泡壁與短取樣時間下的無質量純量場不等式。速度以光速為單位取 1，取樣比為 0.1，式（22）給出 (3/4) × √(3/π) / 0.1² = 73.29 個普朗克長度。乘以 1.616255 × 10⁻³⁵ m 得 1.18 × 10⁻³³ m。式（23）先取整到 100，則為 1.62 × 10⁻³³ m。兩者都是特定假設下的上限量級。

- [Pfenning and Ford (1997), Eqs. (19)–(23)](https://arxiv.org/pdf/gr-qc/9702026v3#page=9)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s03-002 · 理想平板的卡西米爾能量密度

**−4.33375258 J/m³** · 已重算 · 部分支持

假設零溫、理想導體平板且忽略邊緣。相對無限板距的單位面積能量為 −π²ℏc/(720 a³)。再除以本文設定的板距 a = 100 nm = 10⁻⁷ m。取 ℏ = h/(2π)、h = 6.62607015 × 10⁻³⁴ J s、c = 299792458 m/s，平均值為 −4.33375258 J/m³。額外位數僅供核算，不代表實驗精度。

- [Casimir (1948), p. 795, final energy and force equations](https://web.mit.edu/kardar/www/research/seminars/Casimir/Casimir1948.pdf#page=4)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s03-003 · 積分能量的質量當量

**−9.5 × 10⁶² kg** · 已重算 · 支持

無因次速度取 1，對式（27）的線性泡壁積分，將 −(R²/d + d/12)/12 乘以 c²/G，將長度換算為公斤。取 R = 100 m、G = 6.67430 × 10⁻¹¹（SI）及 s03-001 未取整的厚度上限 d，得 −9.47 × 10⁶² kg。若取 100 個普朗克長度則為 −6.94 × 10⁶² kg。式（29）報 −6.2 × 10⁶⁵ g，僅量級相符。帶負號的上界對應絕對值下限。

- [Pfenning and Ford (1997), Eqs. (22), (23), (27)–(29)](https://arxiv.org/pdf/gr-qc/9702026v3#page=9)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s04-001 · 氫氧燃燒比能量

**1.34 × 10⁷ J/kg** · 已重算 · 部分支持

氫氧按 H₂ + ½O₂ → H₂O(g) 反應，取生成焓 −241.826 kJ/mol 的絕對值，分母計入兩種反應物。241826 J/mol ÷ 0.0180153 kg/mol ≈ 1.34 × 10⁷ J/kg。各比值用未四捨五入的商計算，不含凝結熱。

- [NIST Chemistry WebBook, Water, molecular weight and gas phase thermochemistry, standard formation enthalpy (CODATA)](https://webbook.nist.gov/cgi/cbook.cgi?Name=water&cTC=on&cTG=on)

### s04-002 · 鈾裂變比能量

**8.2 × 10¹³ J/kg** · 已重算 · 部分支持

依 DOE 的熱量計算，每次裂變計入俘獲光子並扣除逸出微中子，得 187 + 23 − 10 = 200 MeV。鈾質量取 235 u。此處與下三項均採 1.602176634 × 10⁻¹³ J/MeV 和 1.66053906892 × 10⁻²⁷ kg/u，得每公斤燃料約 8.2 × 10¹³ J 熱量，尚未換算成電能。

- [DOE-HDBK-1019/1-93, Nuclear Physics and Reactor Theory, Tables 6–7 and following paragraph, PDF pp. 85–86](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf#page=85)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-003 · 氘氚融合比能量

**3.37 × 10¹⁴ J/kg** · 已重算 · 部分支持

將表列 17.589 MeV 除以各一個氘、氚原子的總質量 (2.01410177812 + 3.0160492779) u，換算得 3.37 × 10¹⁴ J/kg，約為化學基準的 2.5 × 10⁷ 倍。此比值未計入設備質量與耗電。

- [IAEA Technical Reports Series 357, Table 5.4, D–T channel, p. 49 (PDF p. 59)](https://nds.iaea.org/records/a8fmf-nx198/files/technical-reports-series-357.pdf?download=1#page=59)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-004 · 氘氘融合分支

**8.7 × 10¹³ J/kg** · 已重算 · 部分支持

假設兩個主要分支權重相同，每對氘原子放能 (3.27 + 4.03)/2 = 3.65 MeV。除以 2 × 2.01410177812 u 並換算得 8.7 × 10¹³ J/kg，不計產物的後續反應。

- [Maisonnier, EFDA, Fusion Reaction, slide 7, D–D channels](https://aries.pppl.gov/LIB/MEETINGS/0407-Erice/Maisonnier.pdf#page=7)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-005 · 質子與硼融合比能量

**7.0 × 10¹³ J/kg** · 已重算 · 部分支持

三個 α 粒子的主要分支取 8.7 MeV，反應物總質量近似為 (1 + 11) u，換算得 7.0 × 10¹³ J/kg。此估算不含次級反應和發電效率。

- [Scientific Reports 6, 21202 (2016), abstract, primary proton–boron-11 reaction](https://pmc.ncbi.nlm.nih.gov/articles/PMC4756368/)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-006 · 湮滅比能量

**9 × 10¹⁶ J/kg** · 已重算 · 部分支持

假設等質量的正反物質靜質量全數轉為能量，以兩者總質量為分母。E/m = (299792458 m/s)² ≈ 8.99 × 10¹⁶ J/kg，取一位有效數字為 9 × 10¹⁶ J/kg。可回收能量可能更低。

- [NIST CODATA, Speed of light in vacuum, exact SI value](https://physics.nist.gov/cuu/Constants/Value/c.html)

### s04-007 · 氘氚反應質量差

**17.6 MeV** · 已重算 · 支持

以中性原子與中子質量差 (2.01410177812 + 3.0160492779 − 4.00260325413 − 1.00866491606) u 乘上 931.49410372 MeV/u，得 17.5893 MeV，與 IAEA 的 17.589 MeV 一致，取概數為 17.6 MeV。電子靜質量相消，此精度可忽略電子束縛能修正。中子占比另據 Teofilo 式 2.1 的能量分配。

- [IAEA Technical Reports Series 357, Table 5.4, D–T channel, p. 49 (PDF p. 59)](https://nds.iaea.org/records/a8fmf-nx198/files/technical-reports-series-357.pdf?download=1#page=59)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [NIST, Atomic Weights and Isotopic Compositions for Helium, helium-4 row](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=2)
- [CODATA 2022, neutron mass in u, PDF p. 47](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)
- [Teofilo, DIRD 30, Eq. (2.1), reaction energy split](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_30-DIRD_Aneutronic_Fusion_Propulsion.pdf)

### s04-008 · 2022 年 12 月 NIF 標靶增益

**1.54** · 已重算 · 支持

融合產能除以到達標靶的雷射能量，3.15 MJ ÷ 2.05 MJ ≈ 1.5366，取兩位小數得 1.54。分母未計入設施耗電。

- [LLNL, Achieving Fusion Ignition, December 5, 2022 shot](https://lmf.llnl.gov/science/achieving-fusion-ignition)

### s04-009 · 2025 年 4 月 NIF 標靶增益

**4.13** · 已重算 · 支持

8.6 MJ ÷ 2.08 MJ ≈ 4.1346，標靶增益取 4.13。若視雷射輸入為固定值，原報告的產能不確定度對增益不確定度的貢獻為 0.45/2.08 ≈ 0.22。未計電力損失。

- [LLNL, Achieving Fusion Ignition, April 7, 2025 shot](https://lmf.llnl.gov/science/achieving-fusion-ignition)

### s04-010 · 閃光燈供能

**330 MJ** · 僅核對原文 · 支持

LLNL 列出每次輸送至閃光燈的能量接近 330 MJ，儲能約 400 MJ。這些設備概數缺少單次實驗的實測紀錄，無法獨立重建實際輸送能量或全設施用電量。

- [LLNL, Power Conditioning System, opening two paragraphs](https://lmf.llnl.gov/about/how-nif-works/power-conditioning-system)

### s04-011 · 海水含氘量

**33 g/m³** · 僅核對原文 · 支持

ITER 估計海水含氘量約為 33 g/m³。僅作量級比對，取參考水氘氫比 R = 155.76 × 10⁻⁶，得每噸水含氘 (10⁶/18.0153) × 2R/(1+R) × 2.01410177812 ≈ 34.82 g。海水鹽度、密度和同位素比例有差異，無法據此精確重建每立方公尺海水中的氘含量。

- [ITER FAQ, Will fusion run out of fuel?](https://www.iter.org/faqs)
- [IAEA-TECDOC-1247, Table I, hydrogen isotope ratio of V-SMOW, PDF p. 46](https://www-pub.iaea.org/MTCD/Publications/PDF/te_1247_prn.pdf#page=46)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [NIST Chemistry WebBook, Water, molecular weight and gas phase thermochemistry, standard formation enthalpy (CODATA)](https://webbook.nist.gov/cgi/cbook.cgi?Name=water&cTC=on&cTG=on)

### s04-012 · 海洋氘總量

**4.4 × 10¹³ 公噸** · 已重算 · 部分支持

將 ITER 的 33 g/m³ 均勻套用於 NOAA 估計的海洋體積。1.335 × 10⁹ km³ × 10⁹ m³/km³ × 33 g/m³ ÷ 10⁶ g/噸 = 4.4055 × 10¹³ 噸，取概數為 4.4 × 10¹³ 噸。僅估算總量，可回收量仍未知。

- [NOAA National Ocean Service, Where is all of Earth’s water?, ocean volume estimate](https://oceanservice.noaa.gov/facts/wherewater.html)
- [ITER FAQ, Will fusion run out of fuel?](https://www.iter.org/faqs)

### s04-014 · 氚半衰期

**12.3 年** · 已重算 · 支持

依 NIST 綜述表 4 最後四筆採用值取平均，(4499 + 4503 + 4500 + 4499)/4 = 4500.25 日，按每年 365.25 日換算為 12.321 年。由已發表的評估值可重現 12.3 年。NIST 建議值為 4500 ± 8 日，本文未重新擬合原始衰變資料。

- [Canadian Nuclear Safety Commission, INFO-0766, Standards and Guidelines for Tritium in Drinking Water, §1.1](https://www.cnsc-ccsn.gc.ca/eng/nuclear-safety-security/science-research-health/health/tritium/standards-and-guidelines-for-tritium-in-drinking-water/)
- [Lucas and Unterweger, Comprehensive Review and Critical Evaluation of the Half-Life of Tritium, Table 4, pp. 547–548](https://nvlpubs.nist.gov/nistpubs/jres/105/4/j54luc2.pdf#page=7)

### s04-015 · 零點能項

**2 × 10⁷¹ GeV⁴** · 已重算 · 支持

每個波向量取一個自由模式，零點因子為 1/2，三維動量採硬截斷且忽略質量。以 Λ 表示截斷能量，自然單位下結果為 Λ⁴/(16π²)。約化普朗克能量 √(ℏc⁵/(8πG)) 除以 1.602176634 × 10⁻¹⁰ J/GeV 得 2.4353 × 10¹⁸ GeV。代入得 2.2274 × 10⁷¹ GeV⁴，取一位有效數字。此項取決於正規化方式。

- [Weinberg (1989), §III, Eqs. (3.5)–(3.6)](https://doi.org/10.1103/RevModPhys.61.1)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s04-016 · 抵消精度

**>118 位十進位數** · 已重算 · 支持

以 s04-015 未取整的單項和當時總和絕對值約 10⁻⁴⁷ GeV⁴ 的上限相比，取比值的常用對數約為 118.35。這說明原文為何在該截斷條件下要求抵消精度超過 118 位十進位數。這是歷史量級比較，不是量測精度。

- [Weinberg (1989), §III, paragraph following Eq. (3.6)](https://doi.org/10.1103/RevModPhys.61.1)

### s06-001 · 理想奈米碳管

**100–200 GPa** · 僅核對原文 · 支持

作者引述理想單壁管的理論強度為 100–200 GPa。以 1 TPa 為參考模數，兩端應力相當於模數的 0.10–0.20 倍。這項比較不能推知斷裂應變。本次未重跑原子尺度模型。

- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, abstract](https://www.nature.com/articles/s41467-019-10959-7)

### s06-002 · 管束應力

**80 GPa** · 僅核對原文 · 支持

摘要按管壁截面報告約 80 GPa，按工程截面報告 43 GPa。經處理的七管束在應變 10.99% 時，1247.9 nN / 15.8005 nm² = 78.98 GPa。表列第二面積須作堆積修正，得 1247.9 × 0.9069 / 26.2480 = 43.12 GPa。此點尚未達峰值，最大張力為應變 12.58% 時的 1389.9 nN。不能將單次加載歷程取平均來重建摘要數值。

- [Bai et al. (2018), Carbon nanotube bundles with tensile strength over 80 GPa, abstract](https://www.nature.com/articles/s41565-018-0141-z)
- [Bai et al. (2018), Carbon nanotube bundles with tensile strength over 80 GPa, Supplementary Table S7 and note, pp. 10–11, CNTB-7 with STR treatment](https://static-content.springer.com/esm/art%3A10.1038%2Fs41565-018-0141-z/MediaObjects/41565_2018_141_MOESM1_ESM.pdf#page=10)

### s06-003 · 割線模數

**1.0 TPa** · 已重算 · 支持

假設初始應力為零且夾持處無滑移，以取概數的斷裂點算得割線模數 50 GPa / 0.05 = 1000 GPa = 1.0 TPa。作者對 (15,8) 單管的擬合結果為 1.05 ± 0.08 TPa。本次未重做曲線擬合。

- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Results, discussion of Fig. 2f](https://www.nature.com/articles/s41467-019-10959-7)
- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Supplementary Fig. 2, p. 4, (15,8) tube](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-019-10959-7/MediaObjects/41467_2019_10959_MOESM1_ESM.pdf#page=4)

### s06-004 · 外壁比強度

**29000 kN·m/kg** · 已重算 · 部分支持

只計最外壁承擔的負荷與質量。截面積取 πDt，1340 nN / (π × 20 nm × 0.34 nm) = 62.73 GPa，原表列 63 GPa。假設管壁密度 2200 kg/m³，則 63 × 10⁹ / 2200 / 1000 = 28,636 kN·m/kg，約為 29,000。Yu 提供應力數據，管壁密度為本文假設。因未計內壁質量，此例僅適用於外壁。

- [Yu et al. (2000), Strength and Breaking Mechanism of Multiwalled Carbon Nanotubes Under Tensile Load, pp. 638–639, Table 1, tube 5](https://utw10193.utweb.utexas.edu/Archive/RuoffsPDFs/85.pdf#page=2)

### s06-005 · 石墨烯強度

**130 GPa** · 已重算 · 支持

以石墨層間距 0.335 nm 為名義厚度，單層材料每單位寬度的斷裂力換算為 42 N/m / (0.335 × 10⁻⁹ m) = 125.37 GPa，取兩位有效數字約為 130 GPa。此為已發表壓痕試驗結果的等效應力換算。

- [Lee et al. (2008), Measurement of the elastic properties and intrinsic strength of monolayer graphene, pp. 385–388, abstract and graphite spacing](https://doi.org/10.1126/science.1157996)

### s06-006 · 石墨烯彈性模數

**1.0 TPa** · 已重算 · 支持

將面內剛性除以同一名義厚度，340 N/m / (0.335 × 10⁻⁹ m) = 1.015 TPa，單層等效楊氏模數約為 1.0 TPa。換算沿用文獻剛性，未重新擬合壓痕資料。

- [Lee et al. (2008), Measurement of the elastic properties and intrinsic strength of monolayer graphene, pp. 385–388, abstract and graphite spacing](https://doi.org/10.1126/science.1157996)

### s06-007 · 理想強度估算

**≈ E/10** · 僅核對原文 · 支持

作者將理想晶體的強度量級估為 E/10。取 E = 1 TPa 時，E/10 = 100 GPa。此例套用文獻係數，未獨立推導係數，也未計入負載方向及缺陷。

- [Nie et al. (2019), Approaching diamond’s theoretical elasticity and strength limits, Introduction, first paragraph](https://www.nature.com/articles/s41467-019-13378-w)

### s06-008 · 紡絲纖維強度

**4.2 GPa** · 僅核對原文 · 支持

期刊報告 4.2 GPa。Taylor 更新的博士論文章節說明，同一卷纖維的 17 個試樣擬合出 Weibull 標稱強度 4.2 ± 0.15 GPa，最大實測值為 4.57 GPa。所列相對不確定度為 100 × 0.15 / 4.2 ≈ 3.57%。圖中未逐筆表列 17 次斷裂數據，無法據此精確重擬。

- [Taylor et al. (2021), Improved properties, increased production, and the path to broad adoption of carbon nanotube fibers, abstract](https://www.sciencedirect.com/science/article/pii/S0008622320307193)
- [Taylor, Rice University dissertation, updated chapter 4, pp. 40–41, Fig. 4.5 and discussion](https://repository.rice.edu/bitstreams/1ef50c64-cd74-400c-b8d7-747066d18988/download#page=58)

### s06-009 · 單管強度範圍

**25–66 GPa** · 已重算 · 支持

管壁截面取 πdt，厚度 t = 0.34 nm。表列應力中心值依序為 66、59、57、52、47、45、44、43、43、43、43、40、40、37、36、25 GPa。最低為 (27,5) 管的 25 GPa，最高為 (13,12) 管的 66 GPa。樣本範圍 25–66 GPa 不含誤差棒。

- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Supplementary Table 2, p. 9, all 16 experimental rows](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-019-10959-7/MediaObjects/41467_2019_10959_MOESM1_ESM.pdf#page=9)
- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Results, nominal area definition near Fig. 2f](https://www.nature.com/articles/s41467-019-10959-7)

### s06-010 · 強耦合常數

**0.1180 ± 0.0009** · 已重算 · 支持

在 Z 質量尺度，PDG 將晶格與非晶格結果作等權平均。(0.1184 + 0.1175) / 2 = 0.11795，四捨五入為 0.1180。依原文方法，不確定度取平均 (0.0008 + 0.0010) / 2 = 0.0009。此處僅重算 2023 年結果的最後合併步驟。

- [Particle Data Group (2024), Quantum Chromodynamics, p. 39, Eqs. (9.23)–(9.25)](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf#page=39)

### s06-011 · 精細結構常數

**≈ 7.3 × 10⁻³** · 已重算 · 支持

將低能精細結構常數的建議倒數 137.035999177(21) 取倒數。中心值得 1 / 137.035999177 ≈ 0.00729735256433，約 7.3 × 10⁻³。此處只核對同次調整的數值是否互為倒數。不同尺度的耦合常數無法預測強度比。

- [CODATA recommended values of the fundamental physical constants, 2022 adjustment, Table XXXIII, p. 45, inverse fine-structure constant](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s06-012 · 電漿壽命

**≈ 10⁻²³ s** · 僅核對原文 · 支持

CERN 報告重離子碰撞中電漿的特徵壽命約為 10⁻²³ 秒。光在這段時間行進 299792458 m/s × 10⁻²³ s ≈ 3 fm。此換算只檢查量級。報導未提供足以重建壽命或確定電漿尺寸的逐事件資料。

- [CERN, ATLAS observes top quarks in lead–lead collisions, 15 November 2024, paragraph on QGP lifetime](https://home.cern/atlas-observes-top-quarks-lead-lead-collisions/)
