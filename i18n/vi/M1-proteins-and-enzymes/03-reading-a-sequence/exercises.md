---
title: Bài tập
source: content/M1-proteins-and-enzymes/03-reading-a-sequence/exercises.md
source_hash: "d5f4f784"
translator: agent:m1-ch03
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:m1-03-pick-a-column {level=1 kind=context}
Với mỗi cặp, hãy nói bạn sẽ thử cột nào trước (điện tích, kích thước hay sự bám giữ) và vì sao.

1. Hai protein cùng khối lượng, với điểm đẳng điện 5 và 9.
2. Hai protein có điểm đẳng điện 6, với khối lượng 15 000 và 150 000.
3. Một enzyme giữ chặt một chất màu nào đó, trong một dịch chiết có hàng trăm protein khác đủ mọi kích thước và điện tích.
:::

::: exercise exr:m1-03-table-to-fill {level=1 kind=computation}
Một lần tinh sạch enzyme từ tế bào nấm men, với số đặt ra:

| Bước | Toàn bộ protein (mg) | Hoạt độ (đơn vị) |
| --- | --- | --- |
| dịch chiết | 5 000 | 20 000 |
| cột điện tích | 400 | 16 000 |
| cột bám giữ | 6 | 12 000 |

Hãy tính hoạt độ riêng, hiệu suất và mức tăng cho mỗi bước. Riêng từng bước, bước nào cho mức tăng lớn hơn?
:::

::: exercise exr:m1-03-tag-and-count {level=1 kind=context}
Một protein tinh sạch nhận nhãn vàng, rồi đến acid nóng. Với mỗi kết quả, hãy nói có ít nhất bao nhiêu loại chuỗi.

1. Valine vàng, và lysine với cái vòng trên mạch bên.
2. Valine vàng và methionine vàng, lượng bằng nhau.
3. Chỉ có alanine vàng, nhưng một bản gel có SDS cho hai vạch.
:::

::: exercise exr:m1-03-trypsin-cuts {level=1 kind=context}
Chuỗi A của insulin lợn là GIVEQCCTSICSLYQLENYCN, và chuỗi B là FVNQHLCGSHLVEALYLVCGERGFFYTPKA.

1. Hãy viết các mảnh mà trypsin tạo ra từ hai chuỗi sau khi các cầu đã bị bẻ gãy.
2. Mỗi mảnh có bao nhiêu gốc?
:::

::: exercise exr:m1-03-overlap-thirteen {level=2 kind=data}
Một peptide đặt ra gồm 13 gốc có serine ở đầu amino. Trypsin cho EF, GWVK, LYAR và SMK. Chymotrypsin cắt sau F, W và Y và cho ARGW, SMKLY và VKEF.

1. Tìm trình tự.
2. Mảnh trypsin nào bạn đặt được vào chỗ mà không cần bộ thứ hai?
3. Một người cùng làm đánh mất mảnh VKEF. Có còn tìm được thứ tự không?
:::

::: exercise exr:m1-03-maximum-gain {level=2 kind=derivation}
Một protein chiếm phần $s$ của toàn bộ protein trong một dịch chiết.

1. Chứng tỏ rằng mức tăng độ sạch không thể lớn hơn $1/s$.
2. Tính mức tăng lớn nhất cho ovalbumin, với phần 0,54, và cho lysozyme, với 0,035.
3. Một nghiên cứu báo cáo mức tăng khoảng 40 cho lysozyme từ lòng trắng trứng với một loại hạt [@show2021]. Con số này cao hơn giới hạn của bạn. Hãy nêu hai lí do vì sao một mức tăng được báo cáo có thể lớn hơn $1/s$ mà không ai gian dối.
:::

::: exercise exr:m1-03-gel-mass {level=2 kind=computation}
Trên một bản gel với số đặt ra, một chất chuẩn 80 000 chạy được \qty{12}{mm} và một chất chuẩn 20 000 chạy được \qty{42}{mm}. Quãng đường nằm trên một đường thẳng theo logarit của khối lượng.

1. Bao nhiêu milimét ứng với hệ số 2 về khối lượng?
2. Một vạch nằm ở \qty{27}{mm}. Khối lượng của nó là bao nhiêu?
3. Quy tắc đúng trong khoảng 10 phần trăm. Giá trị thật có thể nằm giữa những khối lượng nào?
:::

::: exercise exr:m1-03-machine-choice {level=2 kind=computation}
Một protein có 129 gốc. Máy của bạn có hiệu suất 0,98 ở mỗi vòng, và bạn đọc được chừng nào còn 0,3 số chuỗi đúng nhịp.

1. Từ đầu amino bạn đi được bao xa?
2. Bạn cần ít nhất bao nhiêu mảnh cho cả chuỗi, nếu có thể cắt ở chỗ nào tuỳ thích?
3. Trypsin cắt lysozyme của gà mái thành 18 mảnh, mảnh dài nhất có 23 gốc. Ở gốc cuối của mảnh này, sau 23 vòng, phần chuỗi còn đúng nhịp là bao nhiêu?
4. Vì sao một bộ mảnh vẫn chưa đủ?
:::

::: exercise exr:m1-03-repeat-pairs {level=2 kind=data}
Chuỗi B của insulin là FVNQHLCGSHLVEALYLVCGERGFFYTPKA.

1. Tìm ba cặp láng giềng đứng trong nó hai lần, cùng vị trí của chúng.
2. Những gốc nào có thể đứng sau cặp Leu-Val? Điều này nghĩa là gì với một nhà hoá học chỉ có những mảnh hai gốc?
3. Mọi mảnh ba gốc trong chuỗi này có khác nhau không? Có bao nhiêu mảnh?
:::

::: exercise exr:m1-03-read-the-ladder {level=2 kind=data}
Một mảnh trypsin khác của lysozyme gà mái được tính theo cùng cách như trong @ex:m1-03-mass-ladder. Các vạch là 175,12, 288,20, 474,28, 545,32, 673,38, 772,45, 887,47, 988,52, 1 045,54.

Khối lượng các gốc: G 57,02, A 71,04, V 99,07, T 101,05, L và I 113,08, D 115,03, K 128,09, Q 128,06, W 186,08, R 156,10.

1. Hãy đọc mảnh ấy từ đầu amino đến đầu carboxyl.
2. Ở bước nào bạn cần một máy tốt, và vì sao?
3. Gốc nào bạn không gọi tên chắc chắn được?
:::

::: exercise exr:m1-03-blocked-end {level=2 kind=context}
Bạn nạp một protein tinh sạch vào máy Edman. Nó có một vạch trên gel, và thuỷ phân cho thấy mọi gốc thường gặp. Máy không cho một chữ cái nào.

1. Lí do có khả năng nhất là gì?
2. Hãy đề xuất một thí nghiệm vẫn cho bạn một phần trình tự.
3. Bạn sẽ thấy gì nếu lí do là máy hỏng? Hãy nêu một đối chứng.
:::

::: exercise exr:m1-03-bridge-hunt {level=2 kind=context}
Một protein đặt ra là một chuỗi có ba cysteine, ở các vị trí 5, 20 và 40. Nó có một cầu. Trypsin cắt nó ở giữa cả ba. Hai trong số các cysteine nối với nhau và cysteine thứ ba tự do.

1. Ba cầu nào là có thể?
2. Bạn cắt khi cầu còn đóng, và bạn tìm thấy một mảnh tách làm hai khi bẻ cầu. Hai phần ấy giữ các gốc 1 đến 9 và 33 đến 47. Đó là cầu nào?
3. Vì sao nếu được thì nên cắt ở pH hơi acid, hoặc khi sulfur tự do đã bị chặn?
:::

::: exercise exr:m1-03-count-orders {level=2 kind=estimation}
Có thể làm ra bao nhiêu chuỗi 21 gốc khác nhau từ 20 loại? Giả sử bạn có mỗi chuỗi một phân tử, với khối lượng trung bình \qty{110}{g/mol} cho mỗi gốc. Hãy ước lượng khối lượng của cả đống tính bằng kilôgam, và so với khối lượng Trái Đất, \qty{6e24}{kg}. Làm lại với các chuỗi 30 gốc.
:::

::: exercise exr:m1-03-design-the-overlap {level=3 kind=context}
Bạn muốn biết trình tự của một chuỗi 60 gốc. Bạn có trypsin, chymotrypsin, một acid cắt chậm giữa aspartic acid và proline, một máy Edman đọc được 40 gốc, và một máy khối phổ. Hãy viết một kế hoạch có nhiều nhất sáu bước. Với mỗi bước, hãy nói kết quả nào sẽ cho thấy đã có gì đó sai.
:::

::: exercise exr:m1-03-four-insulins {level=3 kind=data}
Hãy tra insulin của bốn loài vật nữa trong UniProt, chẳng hạn của gà, thỏ, chó và ngựa. Viết các gốc A8, A9, A10 và B30 cạnh bảng trong @sec:one-exact-sequence, và đếm mọi khác biệt còn lại. Các khác biệt có trải đều trên 51 vị trí không? Hãy đề xuất một cách giải thích, và nói thêm dữ liệu nào có thể chứng tỏ nó sai.
:::
