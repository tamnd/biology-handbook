---
title: Bài tập
source: content/F7-laboratory-methods/14-weighing/exercises.md
source_hash: "7ae16bd1"
translator: agent:f7-ch14
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Khối lượng của các amino acid nằm trong bảng ở @sec:peptides-from-one-cut.

::: exercise exr:f7-14-cut-pgk1 {level=1 kind=computation}
Protein Pgk1 của nấm men có đoạn này ở gần đầu: SLSSKLSVQDLDLKDKRVFIRVDFNVPLDGK [@uniprotpgk1yeast].

1. Hãy cắt nó như trypsin cắt. Có bao nhiêu mảnh?
2. Tính khối lượng của VFIR.
3. Những mảnh nào quá ngắn để gọi tên một protein?
:::

::: exercise exr:f7-14-count-the-heads {level=1 kind=computation}
Bốn nhóm đỉnh bắt đầu ở giá trị thứ nhất, và đỉnh kế tiếp theo sau. Hãy cho biết điện tích và khối lượng của từng nhóm.

1. 659,86 và 660,19
2. 659,86 và 660,36
3. 659,86 và 660,86
4. 659,86 và 660,11
:::

::: exercise exr:f7-14-dust-in-the-list {level=1 kind=context}
Một bài báo về nấm men liệt kê mười protein bám vào Hsp104. Hai trong số đó là keratin của người và một là trypsin của lợn. Các tác giả viết rằng đây là "những bạn ghép bất ngờ".

1. Ba protein ấy từ đâu đến?
2. Đối chứng nào đã có thể cho thấy điều đó?
3. Có phải lỗi của phép tìm kiếm không?
:::

::: exercise exr:f7-14-a-row-of-charges {level=2 kind=derivation}
Một protein nguyên vẹn bay với nhiều proton và tạo thành một hàng đỉnh, mỗi đỉnh có nhiều hơn đỉnh bên phải nó một proton.

1. Hai đỉnh cạnh nhau đứng ở $a$ (với $z$ proton) và ở $b$ (với $z + 1$ proton), và $p$ là khối lượng của một proton. Hãy viết khối lượng $M$ theo hai cách, và suy ra $z = (b - p)/(a - b)$.
2. Một hàng có hai đỉnh cạnh nhau ở 1431,5 và 1301,5. Điện tích và khối lượng là bao nhiêu?
3. Đó có thể là protein nào của chương này?
:::

::: exercise exr:f7-14-read-another-ladder {level=2 kind=data}
Trong tệp mở, một ion có hai proton được chọn ở 714,8292 vào phút 15,7. Đây là các phần y của nó.

| y$_1$ | y$_2$ | y$_3$ | y$_4$ | y$_5$ | y$_6$ | y$_7$ | y$_8$ | y$_9$ | y$_{10}$ | y$_{11}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 175,12 | 289,16 | 390,21 | 461,25 | 589,31 | 690,35 | 804,40 | 951,47 | 1065,51 | 1152,54 | 1281,58 |

1. Khối lượng của peptide là bao nhiêu?
2. Hãy đọc mười chữ từ các bậc, và chữ cuối cùng từ y$_1$.
3. Chữ đầu tiên không có trong cái thang. Hãy tìm nó từ khối lượng của cả peptide.
4. Hãy tìm peptide này trong @fig:f7-14-cut.
:::

::: exercise exr:f7-14-two-halves-one-whole {level=2 kind=derivation}
Một peptide có khối lượng $M$ gồm $n$ amino acid.

1. Hãy chỉ ra rằng $b_k + y_{n-k} = M + 2p$, trong đó $p$ là khối lượng của một proton.
2. Một phổ của một peptide có $M = 1044.535$ có các đỉnh ở 373,172; 501,231; 545,320 và 673,378. Những đỉnh nào đi với nhau?
:::

::: exercise exr:f7-14-two-near-neighbours {level=2 kind=computation}
Hai trong ba mảnh của Hsp104 có khối lượng gần như bằng nhau: EASLQEELEPLR với 1412,7147 và ILDSALVTAAQLAK với 1412,8239.

1. Với hai proton, mỗi mảnh đứng ở đâu?
2. Hai khối lượng cách nhau bao nhiêu phần triệu? Một máy có sai số 5 ppm phân biệt được chúng không?
3. Một máy của năm 1994 có cửa sổ một đơn vị về mỗi phía. Khi ấy cái gì phải phân biệt chúng?
4. Hai mảnh rời cột vào những phút khác nhau. Vì sao điều đó giúp ích?
:::

::: exercise exr:f7-14-chance-hits {level=2 kind=estimation}
Phổ của @fig:f7-14-spectrum có 271 đỉnh trong khoảng từ 100 đến 1 700. Một phần tính ra được coi là trúng khi có một đỉnh cách nó không quá 0,02 về mỗi phía.

1. Giả sử các đỉnh trải đều. Các cửa sổ quanh chúng phủ bao nhiêu phần của trục?
2. Với một peptide sai, bạn chờ bao nhiêu lần trúng trên 30?
3. 83 peptide sai ở @ex:f7-14-eighty-four trúng trung bình 1,1 lần. Vì sao lại nhiều hơn?
:::

::: exercise exr:f7-14-another-list {level=2 kind=data}
Một lần chạy cho danh sách này, một ví dụ với số đặt ra.

| Vạch ở | Nửa thật | Nửa đọc ngược |
| --- | --- | --- |
| 10 | 9 000 | 2 100 |
| 20 | 6 400 | 320 |
| 25 | 5 900 | 90 |
| 30 | 5 500 | 44 |
| 40 | 4 100 | 5 |

1. Tính tỉ lệ tên sai ước lượng cho mỗi vạch.
2. Bạn chọn vạch nào cho "nhiều nhất 1 phần trăm"?
3. Khoảng bao nhiêu tên đúng bị mất giữa vạch ở 25 và vạch ở 30?
4. Một đồng nghiệp chỉ tìm trong nửa thật và báo cáo 9 000 tên. Bạn hỏi gì?
:::

::: exercise exr:f7-14-from-names-to-proteins {level=2 kind=estimation}
Một danh sách có 3 600 tên peptide ở mức 1 phần trăm. Các tên đúng rơi vào 500 protein. Mỗi tên sai rơi ngẫu nhiên vào một protein trong số 6 067 protein của nấm men.

1. Có bao nhiêu tên sai?
2. Khoảng bao nhiêu protein có mặt trong danh sách chỉ vì một tên sai?
3. Đó là bao nhiêu phần của số protein?
4. Tỉ lệ này thay đổi thế nào khi một protein cần hai peptide khác nhau?
:::

::: exercise exr:f7-14-near-twins {level=2 kind=context}
Hai histone H2A của nấm men khác nhau ở chỗ này: SAKATKASQEL ở một protein và SAKTAKASQEL ở protein kia.

1. Hãy cắt cả hai. Những mảnh nào khác nhau?
2. Vì sao lần cân thứ nhất không phân biệt được hai mảnh ấy?
3. Tính y$_2$ của mỗi mảnh. Lần cân thứ hai có phân biệt được chúng không?
:::

::: exercise exr:f7-14-a-figure-to-judge {level=2 kind=context}
Một bài báo cho xem một biểu đồ hai cột: cột 37 °C cao gấp ba cột 25 °C. Chú thích viết: "Protein Q, đo bằng khối phổ, một peptide, ba lần bơm cùng một dịch cắt, FDR 1 phần trăm."

1. Cái gì đã được đo?
2. Ba lần bơm cho biết điều gì, và không cho biết điều gì?
3. Hãy nêu tên đối chứng có mặt và hai đối chứng còn thiếu.
4. Con số 1 phần trăm nói gì về tên của riêng peptide này?
:::

::: exercise exr:f7-14-an-uneven-coin {level=3 kind=derivation}
Một nhóm tiết kiệm thời gian bằng một nửa đọc ngược chỉ có số trình tự bằng một phần ba nửa thật.

1. Cho mỗi cặp khớp sai rơi vào nửa đọc ngược với xác suất $q$ và vào nửa thật với xác suất $1 - q$. Hãy đi lại phép chứng minh của @prop:f7-14-decoys-count-the-wrong. Khi có $d$ cặp khớp rơi vào nửa đọc ngược, giá trị kì vọng của số tên sai ở nửa thật là bao nhiêu?
2. Ở đây $q$ bằng bao nhiêu, và phải nhân $d$ với thừa số nào?
3. Cái giá của nửa nhỏ hơn là gì? Hãy nghĩ đến độ tản của một số đếm nhỏ.
:::

::: exercise exr:f7-14-the-next-old-bone {level=3 kind=context}
Bạn được mời đánh giá một kế hoạch: một nhóm sắp đi tìm collagen trong một mẩu xương 50 triệu năm tuổi. Hãy viết một trang. Nêu khẳng định, hai đối thủ của nó, và với mỗi đối thủ là mẫu hay phép so sánh sẽ làm nó lộ ra. Hãy nói những kết quả nào sẽ khiến bạn tin khẳng định, và những kết quả nào thì không. Hãy nói cả điều nhóm ấy nên công bố kèm bài báo.
:::

::: exercise exr:f7-14-score-it-yourself {level=3 kind=data}
Hãy dùng `spectra.csv` và `candidates.csv` của bộ dữ liệu `tryptic-peptides`. Viết một chương trình tính các phần b và y của một peptide và đếm số lần trúng trong khoảng 0,02 ở lần quét 10226.

1. Kiểm tra chương trình của bạn với 25 lần trúng của NTDGSTDYGILQINSR.
2. Tạo peptide đảo ngược của từng nghi phạm trong 84 nghi phạm, để chữ cuối ở nguyên chỗ. Số lần trúng của chúng phân bố ra sao?
3. So phân bố ấy với phân bố của các mảnh nấm men thật. Giả định về đồng xu ở đây trông có công bằng không?
:::
