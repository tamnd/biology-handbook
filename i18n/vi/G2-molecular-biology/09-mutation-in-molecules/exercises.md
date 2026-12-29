---
title: Bài tập
source: content/G2-molecular-biology/09-mutation-in-molecules/exercises.md
source_hash: "5a8cd556"
translator: agent:g2-ch09
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-09-three-rulers {level=1 kind=computation}
Exon 1 của gene beta-globin chứa các vị trí 1 đến 142, intron 1 chứa 143 đến 272, exon 2 chứa 273 đến 495, intron 2 chứa 496 đến 1345. Phần mã hoá bắt đầu ở vị trí 51.

1. c.364G>T: codon nào, chữ thứ mấy của nó, và vị trí nào?
2. Vị trí 125: chữ mã hoá số mấy, codon nào, chữ thứ mấy của nó?
3. c.93-21G>A: vị trí nào?
:::

::: exercise exr:g2-09-which-class {level=1 kind=context}
Hãy xếp các thay đổi codon này vào câm, sai nghĩa và vô nghĩa. Với hai trong số đó, ba loại là không đủ. Hãy nói vì sao.

1. CAG thành TAG
2. CTG thành TTG
3. TGG thành CGG
4. GGT thành GGC
5. TAA thành CAA, ở cuối phần mã hoá
6. ATG thành ACG, ở đầu phần mã hoá
:::

::: exercise exr:g2-09-two-neighbourhoods {level=1 kind=computation}
Hãy viết ra chín láng giềng của AAG (lysine) và của CGA (arginine), rồi đếm các thay đổi câm, sai nghĩa và vô nghĩa. Trong hai codon, codon nào an toàn hơn trước một thay đổi một chữ?
:::

::: exercise exr:g2-09-score-the-site {level=1 kind=computation}
Điểm đầu bình thường của intron 1 đọc là CAG|GTTGGT. Hãy so với CAG|GTAAGT, và đếm số chữ khớp sau mỗi thay đổi.

1. Base 5 của intron, G thành C.
2. Base 6 của intron, T thành C.
3. Base 3 của intron, T thành A.
4. Base 1 của intron, G thành A.

Trong bốn thay đổi, bạn cho rằng thay đổi nào không gây hại? Với thay đổi nào thì cách đếm này đánh lừa bạn?
:::

::: exercise exr:g2-09-newspaper {level=1 kind=context}
Một tít báo bịa ra viết: "Báo động: bảy trong mười người mang một đột biến trong gene của haemoglobin." Bài báo nói về c.9T>C. Hãy viết ba câu để sửa lại cho đúng.
:::

::: exercise exr:g2-09-where-is-the-join {level=1 kind=context}
Bốn gene beta-globin có một điểm dừng sớm: ở codon 18 (vị trí 102), ở codon 40 (vị trí 298), ở codon 100 (vị trí 478) và ở codon 122 (vị trí 1394). Exon 2 kết thúc ở vị trí 495. Hãy dùng quy tắc 50 base. Với gene nào bạn chờ đợi một lượng bản tin bình thường? Với gene nào câu trả lời của bạn kém chắc nhất?
:::

::: exercise exr:g2-09-enzyme-test {level=2 kind=data}
Enzyme MstII cắt DNA ở CCTNAGG, trong đó N là base bất kì [@arishi2021]. Mạch mã hoá của gene bình thường đọc là ACT CCT GAG GAG AAG từ codon 5 trở đi.

1. Chỗ cắt có mặt trong gene bình thường, trong gene của haemoglobin S (GTG), trong gene của haemoglobin C (AAG), và trong gene đã mất chữ A không?
2. Một xét nghiệm cắt DNA của một người bằng enzyme này và thấy một trong hai gene không bị cắt ở chỗ đó. Báo cáo ghi "người mang haemoglobin S". Nó còn có thể là gì khác?
3. Bạn sẽ yêu cầu xét nghiệm thứ hai nào?
:::

::: exercise exr:g2-09-two-letters-gone {level=2 kind=computation}
Từ codon 7 trở đi mạch mã hoá đọc là

```text
GAG GAG AAG TCT GCC GTT ACT GCC CTG TGG GGC AAG GTG AAC GTG GAT GAA
```

Trong c.25_26del, hai chữ A đầu của codon 9 bị mất. Hãy viết các codon mới, dịch chúng bằng bảng của Chương 7, và tìm điểm dừng. Chuỗi có bao nhiêu amino acid, và bao nhiêu trong đó là sai? So với p.Lys9ValfsTer14.
:::

::: exercise exr:g2-09-ag-twice {level=2 kind=computation}
Mạch mã hoá của beta-globin kết thúc như sau, từ codon 145 trở đi:

```text
AAG TAT CAC TAA GCT CGC TTT CTT GCT GTC CAA TTT CTA TTA AAG G
```

Giả sử AG của codon 145 được lặp lại hai lần, nên hàng này bắt đầu bằng AAG AGT ATC.

1. Đọc tiếp đến điểm dừng mới. Chuỗi có bao nhiêu amino acid?
2. Bạn chờ đợi nhiều hay ít bản tin? Hãy nêu lí do.
3. Bạn có chắc rằng ở một người có một gene như thế, tác động sẽ nhẹ không?
:::

::: exercise exr:g2-09-three-hidden-joins {level=2 kind=computation}
Khi base đầu tiên của intron 1 bị đổi, bản tin bị cắt trước điểm cuối exon 1 là 38 hoặc 16 base, hoặc sâu 13 base vào trong intron.

1. Trong mỗi ca bản tin mất hay được thêm bao nhiêu base, và chia cho ba còn dư bao nhiêu?
2. Exon 1 chứa 92 chữ mã hoá. Trong mỗi ca, codon cuối cùng còn trọn vẹn và đúng là codon nào?
3. Một chỗ ẩn thứ tư, trước điểm cuối exon 1 là 15 base, sẽ cho một kiểu protein khác. Kiểu nào?
:::

::: exercise exr:g2-09-odd-and-even {level=2 kind=derivation}
Hãy chứng minh, không cần đếm, rằng số thay đổi câm trong 549 thay đổi là chẵn, và số thay đổi sai nghĩa là chẵn. Từ đó suy ra gì về số thay đổi vô nghĩa? Hãy kiểm tra bằng bảng trong @sec:silent-missense-nonsense.
:::

::: exercise exr:g2-09-new-sickle {level=2 kind=estimation}
Mỗi năm có khoảng 130 triệu đứa trẻ ra đời. Hãy dùng tốc độ $1 \times 10^{-8}$ cho mỗi base trong mỗi thế hệ, và một phần ba tốc độ ấy cho mỗi cách trong ba cách thay. Mỗi năm có khoảng bao nhiêu đứa trẻ nhận thay đổi hình liềm như một đột biến *mới*? So với 10 trong 100 gene ở nhóm châu Phi của Dự án 1000 Genomes. Gần như mọi gene hình liềm đến từ đâu?
:::

::: exercise exr:g2-09-enough-people {level=2 kind=estimation}
Một biến thể nằm trên 1,5 phần trăm nhiễm sắc thể của một nhóm.

1. Khả năng thấy nó ít nhất một lần trong 20 người của nhóm này là bao nhiêu?
2. Bạn cần bao nhiêu người để có khả năng 95 phần trăm?
3. Một nghiên cứu so các bệnh nhân của mình với 200 người khoẻ mạnh, không ai thuộc nhóm này. Nó nói được gì về biến thể ấy?
:::

::: exercise exr:g2-09-test-a-silent-change {level=3 kind=context}
Trong một gia đình có một bệnh di truyền, khác biệt duy nhất tìm thấy trong một gene là một thay đổi câm ở giữa một exon. Hãy lập kế hoạch để tìm ra nó có phải là nguyên nhân không. Nêu câu hỏi, thí nghiệm với tế bào nuôi cấy, hai đối chứng, và kết quả nào sẽ ủng hộ mỗi câu trả lời. Rồi nói thí nghiệm không cho biết được gì.
:::

::: exercise exr:g2-09-all-of-a-gene {level=3 kind=data}
Hãy lấy phần mã hoá của beta-globin từ bộ dữ liệu `beta-globin`. Bằng một bảng tính hoặc một chương trình ngắn, hãy tạo mọi thay đổi một chữ trong 147 codon có nghĩa của nó.

1. Đếm ba loại, và so với 323, 966 và 34.
2. Ở bao nhiêu codon thì một thay đổi có thể tạo ra điểm dừng? Những kiểu codon nào không bao giờ làm được thế?
3. Tính cho mỗi thay đổi sai nghĩa bước của nó trên thang của Kyte và Doolittle. Phần nào trong số đó có bước nhiều nhất là 1?
4. Bạn cần những sự thật nào về protein để nói thay đổi nào trong 966 thay đổi gây hại?
:::
