---
title: Bài tập
source: content/G2-molecular-biology/11-gene-control-in-eukaryotes/exercises.md
source_hash: "cf5b785a"
translator: agent:g2-ch11
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-11-whose-nucleus {level=1 kind=context}
Trong một phép chuyển, tế bào cho có một hạch nhân trong mỗi nhân và hai bộ nhiễm sắc thể. Trứng đến từ những con ếch có hai hạch nhân trong mỗi nhân. Nhân của một trứng có một bộ nhiễm sắc thể và một hạch nhân. Ba con nòng nọc đã nở. Hãy nói với từng con, nhân của ai đã làm ra nó.

1. Một hạch nhân, hai bộ.
2. Một hạch nhân, một bộ.
3. Hai hạch nhân, hai bộ.
:::

::: exercise exr:g2-11-longer-words {level=1 kind=computation}
Dùng cách đếm của @ex:g2-11-how-many-sites, với $6.2 \times 10^9$ chỗ để bắt đầu.

1. Bạn chờ đợi một từ cho trước gồm 6, 8 và 12 chữ xuất hiện bao nhiêu lần?
2. Từ chiều dài nào trở đi, bạn chờ đợi một từ cho trước xuất hiện ít hơn một lần?
:::

::: exercise exr:g2-11-three-rows {level=1 kind=data}
Ba gene đã mất tên. Các con số là số bản phiên mã trên một triệu của GTEx [@gtex2020].

| Gene | Máu | Gan | Cơ | Da |
| --- | --- | --- | --- | --- |
| P | 3,4 | 1,3 | 25 786 | 5,9 |
| Q | 557 | 535 | 1 028 | 2 571 |
| R | 2,5 | 25 201 | 0,2 | 0,8 |

1. Gene nào là gene giữ nhà?
2. Bạn sẽ tìm protein của P ở mô nào, và protein của R ở mô nào?
3. Trong một triệu RNA thông tin, Q ở da nhiều gấp gần năm lần ở gan. Một tế bào da có giữ số bản nhiều gấp năm lần một tế bào gan không?
:::

::: exercise exr:g2-11-what-broke {level=1 kind=context}
Bốn dòng chuột, mỗi dòng có một thay đổi trong DNA. Hãy gọi tên phần có khả năng nhất đã bị đổi: một promoter, một enhancer, một gene của yếu tố phiên mã, hay phần mã hoá của một gene.

1. Một protein vắng mặt ở mọi mô, và gene của nó không cho RNA thông tin ở nơi nào.
2. Cũng protein ấy chỉ vắng mặt ở chân. Ở nơi khác RNA thông tin của nó bình thường.
3. Nhiều protein của hồng cầu cùng thấp một lúc. Các gene của chúng nằm trên mười nhiễm sắc thể.
4. RNA thông tin có mặt với lượng bình thường, nhưng protein kết thúc quá sớm.
:::

::: exercise exr:g2-11-stretched-and-packed {level=1 kind=estimation}
Một nucleosome cùng với đoạn sợi tới nucleosome kế tiếp chiếm khoảng 200 cặp base. Vùng ở xa của các gene globin nằm trước *HBB* 53 684 cặp base.

1. Có bao nhiêu nucleosome nằm giữa hai nơi?
2. Một nucleosome rộng khoảng \qty{11}{nm}. Hàng ấy dài bao nhiêu nếu các cuộn nằm sát nhau trên một đường thẳng? So với \qty{18}{µm} của sợi trần.
:::

::: exercise exr:g2-11-enough-eggs {level=2 kind=computation}
Lấy các hiệu suất của @ev:g2-11-gut-nuclei: 10 trong 726 với nhân ruột, 36 phần trăm với nhân của phôi sớm.

1. Với 726 nhân của phôi sớm thì được bao nhiêu nòng nọc?
2. Bạn lặp lại công việc với nhân ruột. Bạn cần bao nhiêu trứng để thấy ít nhất một con nòng nọc với xác suất 95 phần trăm?
3. Một người khách thử 50 trứng với nhân ruột, không thấy con nòng nọc nào và nói rằng Gurdon sai. Nếu Gurdon đúng thì xác suất của kết quả này là bao nhiêu?
:::

::: exercise exr:g2-11-find-the-boxes {level=2 kind=data}
Đây là một mẩu của mạch mã hoá nằm trước gene *HBB* của người [@ensembl2026]:

5'-GGAGCCACACCCTAGGGTTGGCCAATCT-3'

1. Tìm chỗ gắn CCACACCCT của KLF1 và hộp CCAAT.
2. Viết mạch đối của chỗ gắn KLF1, bắt đầu từ đầu 5' của chính nó.
3. Một ngón tay kẽm lấy ba chữ. Chỗ gắn này cần bao nhiêu ngón, và KLF1 có bao nhiêu?
4. Bạn chờ đợi chỗ gắn này xuất hiện tình cờ bao nhiêu lần trong hệ gene? Điều đó nghĩa là gì cho việc tìm các gene của KLF1 bằng máy tính?
:::

::: exercise exr:g2-11-lost-g {level=2 kind=data}
Dùng bảng các chỗ tiếp xúc ở @sec:proteins-that-read-the-grooves và mạch 5'-GCGTGGGCG-3'.

1. Trong một chỗ gắn đã đổi, chữ G ở vị trí 5 thành A. Ngón nào và mạch bên nào mất bạn ghép?
2. Trong một chỗ gắn khác, C ở vị trí 8 thành T. Không mạch bên nào trong bảng giữ chữ C này. Vì sao yếu tố vẫn có thể cảm nhận được thay đổi?
3. Bảng cho bao nhiêu liên kết hydrogen với các base, nếu arginine tạo hai và histidine tạo một?
:::

::: exercise exr:g2-11-blood-in-the-sample {level=2 kind=data}
Hồng cầu đem cả *HBB* lẫn *HBA2*, gene của một chuỗi alpha, vào mỗi mẫu.

| Gene | Máu | Gan | Cơ | Vỏ thận |
| --- | --- | --- | --- | --- |
| *HBB* | 267 405 | 367 | 82,9 | 513 |
| *HBA2* | 80 864 | 131 | 27,4 | 197 |

1. Với mỗi mô, hãy tính từ từng gene phần RNA thông tin đến từ máu.
2. Hai gene có khớp nhau không? Bạn sẽ nghĩ gì nếu *HBB* cho 0,1 phần trăm còn *HBA2* cho 5 phần trăm?
3. *PTPRC* là một gene của bạch cầu. Bạn có chờ đợi thấy nó trong mẫu gan không?
:::

::: exercise exr:g2-11-five-constructs {level=2 kind=data}
Một phòng thí nghiệm dựng một gene thử có promoter của chính nó và ba mẩu DNA là K, L và M. (Các con số đặt ra.)

| Dạng được dựng | RNA thông tin ở tế bào gan | RNA thông tin ở tế bào da |
| --- | --- | --- |
| promoter và gene | 1 | 1 |
| K ở phía trước | 40 | 1 |
| K ở phía sau gene, quay ngược | 35 | 1 |
| L ở phía trước, promoter bị lấy ra | 0 | 0 |
| K và M ở phía trước | 3 | 1 |
| K ở phía trước, promoter bị lấy ra | 0 | 0 |

1. K là gì? Ba hàng nào cho thấy điều đó?
2. M làm gì?
3. Bạn nói được gì về L, và dạng nào còn thiếu?
4. Vì sao K chỉ làm việc ở tế bào gan? Hãy nêu một phép thử.
:::

::: exercise exr:g2-11-label-the-cells {level=2 kind=estimation}
Giả sử mỗi yếu tố phiên mã trong một tế bào hoặc có mặt, hoặc không.

1. Với 3 yếu tố, bạn làm được bao nhiêu bộ khác nhau? Với $n$ yếu tố thì sao?
2. Cho một cơ thể có 400 loại tế bào. Bao nhiêu yếu tố là đủ để mỗi loại có một bộ riêng?
3. Chúng ta có 1 639 yếu tố. Vì sao cơ thể dùng nhiều hơn câu trả lời của bạn?
:::

::: exercise exr:g2-11-albumin-pages {level=2 kind=data}
Trong vùng albumin của @fig:g2-11-open-chromatin, dài 40 000 cặp base, tế bào HepG2 có 16 chỗ mở và tế bào K562 có 3, mỗi chỗ dài 150 cặp base. Tín hiệu trung bình là 1,90 ở HepG2 và 0,60 ở K562.

1. Bao nhiêu phần của vùng này mở ở mỗi dòng tế bào?
2. Số chỗ mở khác nhau bao nhiêu lần, và tín hiệu trung bình khác nhau bao nhiêu lần?
3. Với vùng globin, tín hiệu trung bình khác nhau 32 lần. Hãy nêu một lí do có thể có khiến con số ở đây nhỏ hơn.
:::

::: exercise exr:g2-11-gene-for-toes {level=2 kind=context}
Một tờ báo viết: "Các nhà khoa học tìm ra gene cho ngón chân thừa ở mèo. Nó tên là *Lmbr1*."

1. Điều gì đúng, và điều gì sai?
2. Có người xoá toàn bộ phần mã hoá protein của *Lmbr1* ở một con chuột, nhưng để lại intron có công tắc. Bạn tiên đoán gì về chân của nó, và vì sao?
3. Viết một tít báo hay hơn, dài nhất là 12 từ.
:::

::: exercise exr:g2-11-doubt-in-numbers {level=3 kind=derivation}
Gọi $f$ là phần tế bào đi lạc trong số tế bào cho, và gọi $e$ là hiệu suất của một nhân đi lạc. Các nhân đúng loại luôn thất bại.

1. Chỉ ra rằng hiệu suất bạn thấy là $y = f\,e$, rồi tìm $f$ cho các nhân ruột năm 1962 với $e = 0.36$. Bạn cần giá trị $f$ nào nếu mọi nhân đi lạc đều thành công?
2. Năm 1975, chưa tới một tế bào trong 1 000 không có keratin, và sáu trong 129 nhân cho nòng nọc. Chỉ ra rằng xác suất có sáu tế bào đi lạc trở lên trong 129 nhiều nhất là $\binom{129}{6} f^6$.
3. Thay $f = 0.001$ vào. Mối nghi ngờ còn lại gì?
4. Những con chuột từ tế bào B và T không cần phép tính nào như vậy. Vì sao?
:::

::: exercise exr:g2-11-plan-the-switch-test {level=3 kind=context}
Một mẩu dài 600 cặp base nằm cách gene G 80 000 cặp base và chỉ mở trong tế bào thần kinh. Một người bạn nói: "Đó là enhancer thần kinh của G." Hãy lập kế hoạch các phép thử trên một trang. Nói bạn thêm gì, bỏ gì, trong tế bào hay con vật nào, và với những đối chứng nào. Rồi viết một bảng cho biết bạn chờ đợi gì nếu người bạn đúng, nếu mẩu ấy phục vụ một gene khác, và nếu mẩu ấy mở nhưng không làm gì.
:::

::: exercise exr:g2-11-random-genome {level=3 kind=computation}
Tạo một "hệ gene" ngẫu nhiên gồm 1 000 chữ, bằng máy tính hoặc bằng một đồng xu tung hai lần cho mỗi chữ.

1. Đếm từ CACCC trên mạch này, và từ đối của nó là GGGTG. Phép tính nói gì?
2. Bây giờ hãy đòi hai chỗ gắn ở gần nhau: CACCC trên mạch nào cũng được và CCAAT trên mạch nào cũng được, với chữ đầu tiên của chúng cách nhau chưa tới 50 chữ. Bạn tìm thấy một cặp như thế bao nhiêu lần trong mười hệ gene ngẫu nhiên 1 000 chữ?
3. Nói trong hai câu, cặp ấy dạy gì về địa chỉ của một gene.
:::
