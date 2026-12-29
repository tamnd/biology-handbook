---
title: Bài tập
source: content/M1-proteins-and-enzymes/16-families-of-proteins/exercises.md
source_hash: "77187a9c"
translator: agent:m1-ch16
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ.

::: exercise exr:m1-16-fifteen-places {level=1 kind=computation}
Đây là 15 chỗ ở giữa chuỗi alpha và chuỗi beta của người, đặt cạnh nhau, không có chỗ trống.

`SAQVKGHGKKVADAL`

`NPKVKAHGKKVLGAF`

1. Các chữ trùng nhau ở bao nhiêu chỗ, và độ đồng nhất của mảnh này là bao nhiêu?
2. Cả hai chuỗi trùng nhau 45 phần trăm. Hãy nêu một lí do vì sao mảnh này trùng nhiều hơn.
:::

::: exercise exr:m1-16-price-of-gaps {level=1 kind=computation}
Một chỗ trống mất 11 điểm, cộng thêm một điểm cho mỗi ô của nó. Cách bắt cặp của alpha và beta có các chỗ trống dài một, hai và sáu ô, và điểm của nó là 277.

1. Ba chỗ trống mất tất cả bao nhiêu điểm?
2. Các cặp chữ đem lại bao nhiêu điểm?
3. Một người bạn cắt chỗ trống sáu ô thành hai chỗ trống ba ô. Các chữ phải đem lại thêm bao nhiêu điểm để bù cho việc đó?
:::

::: exercise exr:m1-16-five-pairs {level=1 kind=context}
Paralog hay ortholog? Với mỗi cặp, hãy nói điều gì đã xảy ra ở tổ tiên chung cuối cùng.

1. Chuỗi beta của ngựa và của chó.
2. Trypsin và chymotrypsin của bò.
3. Myoglobin của cá nhà táng và myoglobin của người.
4. Chuỗi alpha của cá chép và chuỗi beta của cá chép.
5. Chuỗi alpha của cá chép và chuỗi beta của người.
:::

::: exercise exr:m1-16-read-the-row {level=1 kind=data data=globins}
Hãy nhìn @fig:m1-16-gene-rows.

1. Cả hai hàng có tất cả bao nhiêu bản, và bao nhiêu bản im lặng?
2. Máu của phôi dùng những chuỗi nào, mỗi hàng một chuỗi?
3. Một người thiếu đoạn nhiễm sắc thể 11 có delta và beta. Bạn chờ đợi rắc rối bắt đầu ở tuổi nào, và vì sao không sớm hơn?
:::

::: exercise exr:m1-16-tree-by-hand {level=1 kind=data}
Bốn chuỗi tưởng tượng A, B, C và D khác nhau ở chừng này trong 100 chỗ.

| | B | C | D |
| --- | --- | --- | --- |
| A | 48 | 12 | 50 |
| B | | 47 | 30 |
| C | | | 49 |

1. Hãy vẽ cây.
2. Lần sao chép nào đến trước?
3. Bạn sẽ nghĩ gì nếu A và D khác nhau ở 80 chỗ còn mọi con số khác giữ nguyên?
:::

::: exercise exr:m1-16-when-copied {level=2 kind=computation}
Hãy dùng $d = -\ln(1-p)$ và tốc độ $k = 0.0015$ thay đổi cho mỗi chỗ trong một triệu năm.

1. Hai globin tưởng tượng khác nhau ở 30 phần trăm số chỗ. Chúng tách nhau khi nào?
2. Hai globin khác khác nhau ở 86 phần trăm. Công thức cho kết quả gì?
3. Hãy đổi 86 phần trăm thành 84 phần trăm rồi 88 phần trăm, và tính cả hai thời điểm. Vì sao bạn không nên tin vào thời điểm này?
:::

::: exercise exr:m1-16-three-meets-one {level=2 kind=derivation}
Một nhiễm sắc thể có $n$ gene alpha thành hàng, và chiếc kia của cặp có $m$ gene. Gene số $i$ của chiếc thứ nhất bắt cặp với gene số $j$ của chiếc thứ hai, và một trao đổi xảy ra bên trong cặp gene này.

1. Chứng tỏ rằng hai sản phẩm mang $i + m - j$ và $j + n - i$ gene.
2. Chứng tỏ rằng hai sản phẩm cộng lại luôn có đúng số gene như trước.
3. Một nhiễm sắc thể có ba gene gặp một chiếc chỉ có một gene. Có thể có những cặp sản phẩm nào?
:::

::: exercise exr:m1-16-letters-by-luck {level=2 kind=estimation}
Hãy đặt hai chuỗi không họ hàng dài 139 chỗ chồng lên nhau, không có chỗ trống và không trượt.

1. Nếu cả 20 amino acid phổ biến như nhau thì do may rủi, các chữ trùng nhau ở bao nhiêu chỗ?
2. Trong globin có những amino acid phổ biến hơn. Leucine chiếm khoảng 12,5 phần trăm số chữ, alanine 12,5 phần trăm, valine 11 phần trăm, lysine 8 phần trăm, glycine và histidine mỗi loại 7 phần trăm, và 14 loại còn lại chia nhau phần còn lại gần như đều nhau. Hãy ước lượng lại con số ấy.
3. Mục 1 tìm thấy 30 chỗ ở các chuỗi đã xáo. Phần còn lại từ đâu ra?
:::

::: exercise exr:m1-16-whole-database {level=2 kind=computation}
Trong 1 000 chuỗi đã xáo, 4 chuỗi trùng với alpha ở nhiều chỗ bằng myoglobin. Bây giờ bạn so alpha với mọi chuỗi của một cơ sở dữ liệu, 500 000 chuỗi (một số tròn tự đặt).

1. Bạn chờ đợi bao nhiêu chuỗi không họ hàng tình cờ trùng nhiều bằng myoglobin?
2. Bạn muốn có nhiều nhất một kết quả giả như thế trong cả lần tìm. Trong một lần so sánh, một sự giống nhau do may rủi phải hiếm đến mức nào?
3. Vì sao người ta nhìn điểm số chứ không nhìn số đếm?
:::

::: exercise exr:m1-16-yeast-triad {level=2 kind=data data=families-coordinates}
Trong toạ độ đã xoay của carboxypeptidase Y, tính bằng ångström, oxygen của serine 146 nằm ở (6,684; 0,723; 39,698). Nitrogen gần của histidine 397 nằm ở (7,446; 4,051; 41,337), và nitrogen kia của nó ở (8,370; 4,918; 43,104). Một oxygen của aspartate 338 nằm ở (9,698; 5,582; 45,674).

1. Hãy tính khoảng cách từ serine tới histidine và từ histidine tới aspartate, bằng nanômét.
2. Ở chymotrypsin, hai khoảng cách ấy là 0,28 và 0,26 nanômét. Một liên kết hydrogen giữa nitrogen và oxygen phần lớn dài 0,26 đến 0,33 nanômét. Bạn nhận thấy gì?
3. Cấu trúc này được giải ở độ phân giải 0,28 nanômét, cấu trúc của subtilisin ở 0,078. Bạn coi trọng sự khác nhau ấy đến mức nào?
:::

::: exercise exr:m1-16-four-changes {level=2 kind=context}
Globin của một con vật chưa biết khác myoglobin cá voi ở nhiều chỗ, trong đó có bốn chỗ sau. (a) Ở mặt ngoài, glutamate thay cho aspartate. (b) Isoleucine thay cho valine 68. (c) Glycine thay cho histidine ở vị trí 93. (d) Ở giữa một đoạn xoắn, về phía trong, lysine thay cho leucine.

1. Hãy xếp chúng từ ít hại nhất đến hại nhất, và nêu lí do.
2. Một trong bốn thay đổi làm bạn nghi ngờ rằng protein giữ haem theo cách thông thường. Thay đổi nào?
3. Phép đo nào giải quyết được nghi ngờ của bạn?
:::

::: exercise exr:m1-16-headline {level=2 kind=context}
Một tít báo viết: "Enzyme từ suối nước nóng giống 24 phần trăm với một enzyme của người: chúng ta có chung tổ tiên với vi khuẩn này." Bài báo nói rằng đoạn được so sánh dài 60 amino acid.

1. Hãy nêu hai lí do vì sao con số 24 phần trăm không đỡ nổi tít báo.
2. Bạn sẽ hỏi các tác giả ba điều gì?
3. Tít báo ấy có sai không?
:::

::: exercise exr:m1-16-places-not-drawn {level=3 kind=derivation}
Trong phép thử của Felsenstein, bạn rút 138 lần từ 138 chỗ, và mỗi chỗ có thể ra lại.

1. Khả năng một chỗ nhất định không được rút trong một lần là bao nhiêu, và trong cả 138 lần là bao nhiêu?
2. Chứng tỏ rằng khi có nhiều chỗ, khả năng này tiến gần tới $e^{-1}$.
3. Trung bình có bao nhiêu trong 138 chỗ có mặt ít nhất một lần trong một lần lặp lại?
4. Một chạc chỉ dựa vào hai chỗ của bảng bắt cặp, và nó trở lại khi ít nhất một trong hai chỗ được rút. Nó đứng vững trong bao nhiêu phần của các lần lặp lại? Hãy so với 98 phần trăm của beta và delta.
:::

::: exercise exr:m1-16-bent-clock {level=3 kind=computation}
Chiếc đồng hồ ở Mục 4 cho mọi chỗ thay đổi. Bây giờ hãy giả sử một phần $f = 0.8$ số chỗ được thay đổi, còn một phần năm kia không bao giờ thay đổi.

1. Chứng tỏ rằng số thay đổi cho mỗi chỗ tự do là $d = -\ln(1 - p/f)$.
2. Hãy chỉnh đồng hồ theo cá chép: 71 trong 141 chỗ khác nhau sau 435 triệu năm. Tính thời điểm cho alpha và beta, với 77 trong 139 chỗ, một lần với $f = 1$ và một lần với $f = 0.8$.
3. Số thay đổi đã tăng gần một nửa. Vì sao thời điểm dịch đi ít như vậy?
4. Kết quả của bạn nói gì về những thời điểm lấy từ một chiếc đồng hồ được chỉnh bằng một điểm gần với sự kiện?
:::

::: exercise exr:m1-16-new-cutter {level=3 kind=context}
Từ một cái ao, bạn được một enzyme cắt protein và bị chặn bởi một phân tử tấn công các serine hoạt động. Trình tự của nó không giống gì trong cơ sở dữ liệu.

Hãy lập kế hoạch tìm xem nó thuộc về các chymotrypsin, các subtilisin, các hydrolase alpha/beta, hay không thuộc họ nào. Với mỗi bước, hãy nói nó cho thấy được gì và cần đối chứng nào. Với kết quả nào thì bạn sẽ công bố "một nguồn gốc mới của bộ ba"? Điều gì bạn vẫn chưa loại trừ được?
:::
