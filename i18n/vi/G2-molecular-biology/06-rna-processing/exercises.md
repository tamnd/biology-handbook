---
title: Bài tập
source: content/G2-molecular-biology/06-rna-processing/exercises.md
source_hash: "f669dc97"
translator: agent:g2-ch06
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-06-read-loops {level=1 kind=context}
Một bản tin hoàn chỉnh được cho bắt cặp với một mạch của gene đã nhân dòng. Dưới kính hiển vi, kể từ đầu 5' của bản tin, bạn thấy các phần sau. Các con số là base hoặc cặp base: kép 200, vòng 900, kép 150, vòng 2 400, kép 700.

1. Bạn thấy bao nhiêu exon và intron, và chúng dài bao nhiêu?
2. Ở đầu 3' của bản tin có một sợi mảnh buông tự do. Nó là gì?
:::

::: exercise exr:g2-06-who-is-eaten {level=1 kind=context}
Một enzyme lấy từng nucleotide khỏi RNA, bắt đầu từ đầu 5'. Nó cần một đầu 5' tự do có một phosphate. Điều gì xảy ra với mỗi thứ sau?

1. Một bản tin hoàn chỉnh có mũ.
2. Mảnh nằm sau chỗ cắt ở tín hiệu gắn đuôi, không có mũ và có một phosphate ở đầu 5'.
3. Một intron ở dạng thòng lọng.
:::

::: exercise exr:g2-06-cut-and-join {level=1 kind=computation}
Một gene đặt ra, mạch mã hoá: 5'-ATGGCTCAGGTAAGTCTTGCACTGACTTTCCCTTCAGGATTGGAAATAA-3'. Intron bắt đầu bằng GTAAGT và kết thúc bằng AG cuối cùng có một chữ T và một chữ C đứng trước.

1. Viết bản tin dưới dạng RNA, không có mũ và đuôi.
2. Dịch mã nó. Các codon bạn cần: AUG Met, GCU Ala, CAG Gln, GAU Asp, UGG Trp, AAA Lys, UAA dừng.
3. Chữ A nào có lẽ là A nhánh, và vì sao không phải một chữ A trong các exon?
:::

::: exercise exr:g2-06-score-sites {level=1 kind=data}
U1 khớp tốt nhất với CAG|GTAAGT (viết dưới dạng DNA). Hãy đếm số chữ trùng nhau, trên chín chữ, cho mỗi ranh giới sau, rồi xếp chúng theo thứ tự.

1. CAG|GTTGGT, intron 1 của beta-globin.
2. AGG|GTGAGT, intron 2 của beta-globin.
3. CAG|GCAAGT, một ranh giới đặt ra thuộc loại hiếm có GC.
4. GAA|GTTGGT, bên trong exon 1 của beta-globin.
:::

::: exercise exr:g2-06-lost-signal {level=2 kind=context}
Trong tế bào nuôi trong đĩa, AATAAA của một gene bị đổi thành AAGAAA. AATAAA kế tiếp đứng xa hơn 700 base.

1. Hãy tiên đoán bản tin mới, với độ dài gần đúng của nó.
2. Phần nào của protein thay đổi?
3. Trước khi đổ lỗi cho tín hiệu, bạn cần đối chứng nào?
:::

::: exercise exr:g2-06-time-course {level=2 kind=data}
Một dịch chiết cắt nối nhận 100 phân tử RNA tiền thân có một intron. Các số đếm sau là số đặt ra:

| Phút | RNA tiền thân | Exon 1 tự do | Các exon đã nối |
| --- | --- | --- | --- |
| 0 | 100 | 0 | 0 |
| 15 | 80 | 15 | 5 |
| 30 | 55 | 20 | 25 |
| 60 | 30 | 10 | 60 |

1. Ở phút 30 có bao nhiêu thòng lọng còn gắn exon 2, và bao nhiêu intron tự do?
2. Kiểm tra rằng không có exon 1 nào bị mất.
3. Giữa phút 30 và phút 60, bước nào chậm hơn, bước thứ nhất hay bước thứ hai? Hãy đếm xem mỗi bước đã diễn ra bao nhiêu lần.
:::

::: exercise exr:g2-06-skip-frame {level=2 kind=computation}
Các exon ở giữa của một gene có 90, 76, 113 và 87 base, tất cả đều mã hoá.

1. Exon nào có thể bị bỏ ra, mỗi lần một exon, mà khung đọc phía sau vẫn được giữ?
2. Tìm hai exon cạnh nhau có thể cùng bị bỏ ra.
3. Một mạch acid nucleic ngắn che một ranh giới, và exon bên cạnh bị bỏ qua. Có người nói rằng việc này luôn làm hỏng protein. Hãy đánh giá điều ấy.
:::

::: exercise exr:g2-06-rescue-table {level=2 kind=data}
Một intron đã đổi được thử với U1 bình thường và với một U1 có thay đổi tương ứng. Số đặt ra, tính bằng phần trăm lượng RNA được cắt nối:

| Chữ bị đổi của intron | U1 bình thường | U1 tương ứng |
| --- | --- | --- |
| không chữ nào | 90 | |
| thứ năm | 10 | 70 |
| thứ nhất | 0 | 0 |

1. Dòng của chữ thứ năm cho thấy điều gì?
2. Dòng của chữ thứ nhất cho thấy điều gì, và không cho thấy điều gì?
3. Đối chứng nào còn thiếu ở ô trống, và vì sao bạn muốn có nó?
:::

::: exercise exr:g2-06-copy-or-splice-first {level=2 kind=estimation}
Polymerase đi khoảng 3 800 base một phút, và một intron biến mất khoảng 5 phút sau khi đầu cuối của nó được làm ra.

1. Sao beta-globin mất bao lâu?
2. Intron 1 đã biến mất trước khi cuối gene được sao chưa?
3. Trả lời câu ấy cho intron đầu tiên của dystrophin, gene cần 16 giờ để sao.
:::

::: exercise exr:g2-06-probe {level=2 kind=derivation}
Bạn muốn có một mạch đơn DNA ngắn, dài 20 chữ, bắt cặp trọn vẹn với bản tin hoàn chỉnh của beta-globin mà không bắt cặp như thế với gene. Exon 1 kết thúc bằng 5'-CCCTGGGCAG-3', và exon 2 bắt đầu bằng 5'-GCTGCTGGTG-3'.

1. Viết mạch ấy từ đầu 5' đến đầu 3'.
2. Vì sao nó bắt cặp kém với gene?
3. Nó có bắt cặp với RNA tiền thân chỉ mới bỏ intron 2 không?
:::

::: exercise exr:g2-06-count-forms {level=2 kind=derivation}
Một gene có $n$ exon, mỗi exon có thể có mặt hoặc vắng mặt, với lựa chọn tự do.

1. Chứng tỏ rằng có thể có $2^n$ bản tin.
2. Một gene cần bao nhiêu exon như thế để vượt con số 38 016 của Dscam1?
3. Dscam1 lấy một exon từ mỗi nhóm trong bốn nhóm. Nó cần bao nhiêu exon cho việc ấy?
:::

::: exercise exr:g2-06-judge-headline {level=2 kind=context}
"95 phần trăm số gene của chúng ta làm ra nhiều protein, nên số protein của người gấp nhiều lần số gene." Người viết dẫn một nghiên cứu đếm RNA trong các mô.

1. Nghiên cứu ấy ủng hộ phần nào của câu này?
2. Với phần còn lại, bạn phải đo điều gì?
3. Viết lại câu ấy để nó nói đúng điều đã biết.
:::

::: exercise exr:g2-06-chance-borders {level=3 kind=derivation}
Khớp với U1 là một dấu hiệu tốt đến đâu của một ranh giới?

1. Trong một trình tự ngẫu nhiên có bốn chữ với tỉ lệ bằng nhau, xác suất để chín chữ trùng với CAGGTAAGT ở ít nhất bảy chỗ là bao nhiêu?
2. Bạn chờ đợi bao nhiêu chỗ như thế trong 1 600 chữ? Ở beta-globin có hai: vị trí 143, chỗ bắt đầu của intron 1, và vị trí 378, trong exon 2, với CAAGAAAGT. Hãy so sánh.
3. Bạn chờ đợi bao nhiêu chỗ trong một mạch của bộ gene người, với khoảng 3,1 tỉ base? Điều này nói gì về bộ máy?
:::

::: exercise exr:g2-06-all-gt {level=3 kind=data}
Dùng tệp `gene.fa` của bộ dữ liệu `beta-globin` và một bảng tính hoặc một chương trình ngắn.

1. Tìm mọi GT giữa vị trí 1 và 1608, và cho mỗi chỗ một điểm từ 0 đến 9 theo độ giống với CAGGTAAGT (ba chữ trước GT, và sáu chữ kể từ G).
2. Liệt kê mọi chỗ có điểm từ 6 trở lên. Chúng nằm ở đâu?
3. Nếu lấy hai chỗ tốt nhất, bạn có tìm được hai intron không? Hãy nghĩ ra thêm một phép thử với trình tự để loại các ranh giới giả.
:::

::: exercise exr:g2-06-which-intron-first {level=3 kind=context}
Intron 1 của beta-globin có luôn được lấy ra trước intron 2 không?

1. Giữa bản sao đầy đủ và bản tin hoàn chỉnh, tính cả hai thứ ấy, có thể có bốn RNA nào? Cho độ dài của chúng không kể đuôi.
2. Lập kế hoạch một thí nghiệm tìm ra dạng nào trong hai dạng ở giữa có mặt trong tế bào. Nói bạn đo gì, và nêu hai đối chứng.
3. Kết quả nào sẽ cho thấy không có thứ tự cố định?
:::
