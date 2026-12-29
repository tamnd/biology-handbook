---
title: Bài tập
source: content/F6-programming-for-biologists/12-a-small-world/exercises.md
source_hash: "db983fad"
translator: agent:f6-ch12
reviewed_by: ""
---

Bạn cần giấy kẻ ô, một bút chì và các chương trình của chương này. Một sao là một bài ngắn, và ba sao là một dự án nhỏ.

::: exercise exr:f6-12-three-in-a-corner {level=1 kind=computation}
Ba ô sống tạo thành hình chữ L: một ô, ô ngay dưới nó, và ô ở bên phải của ô dưới ấy. Mọi ô khác đều trống. Hãy vẽ thế giới sau một bước và sau hai bước.
:::

::: exercise exr:f6-12-count-the-looks {level=1 kind=estimation}
Một thế giới có 30 hàng và 40 cột. Với mỗi ô, `neighbours` nhìn vào chính ô ấy và các ô xung quanh.

1. Một bước của thế giới cần khoảng bao nhiêu lần nhìn?
2. Một cái máy nhìn được 100 triệu lần trong một giây. Nó cần khoảng bao lâu cho 100 bước?
:::

::: exercise exr:f6-12-a-generation-by-hand {level=1 kind=computation}
Một quần thể có các bản sao a, b, c, d, e và f ở các chỗ từ 0 đến 5. Cho thế hệ sau, `rng.IntN(6)` cho 4, 0, 4, 2, 5, 4.

1. Thế hệ sau có những chữ nào, theo thứ tự bảng chữ cái, và những chữ nào mất đi?
2. Từ hàng đã sắp xếp này, sáu con số tiếp theo là 3, 2, 5, 3, 1, 4. Hãy viết ra thế hệ thứ ba.
3. Xác suất để một bản sao mới của thế hệ thứ tư là chữ e bằng bao nhiêu?
:::

::: exercise exr:f6-12-corner-and-edge {level=1 kind=computation}
Lưới có 6 hàng và 6 cột.

1. Với `g.neighbours(0, 0)`, các vòng lặp đi qua những hàng và cột nào?
2. Một ô ở góc có bao nhiêu hàng xóm, và một ô ở cạnh có bao nhiêu?
3. Một đồng nghiệp bỏ `max` đi và viết `for r := row - 1`. Chuyện gì xảy ra?
:::

::: exercise exr:f6-12-plus-sign {level=1 kind=data}
Một chương trình chơi một đèn nháy. Sau bước 1, năm ô sống tạo thành một dấu cộng. Sau bước 2, chỉ bốn góc quanh ô giữa còn sống. Sau bước 3, thế giới trống trơn.

1. Những ô nào của bước 1 là sai?
2. Một mẩu nhỏ bị thiếu trong hàm `neighbours`. Mẩu nào? Hãy chỉ ra bằng đầu bên trái của đèn nháy.
:::

::: exercise exr:f6-12-read-the-islands {level=1 kind=data}
Hãy nhìn bảng của 10 000 hòn đảo ở @sec:a-gene-in-a-small-world.

1. Bao nhiêu hòn đảo vẫn còn cả hai biến thể sau 20 thế hệ, và sau 50 thế hệ?
2. Hãy cho thấy tỉ lệ trung bình sau 100 thế hệ suy ra được, gần như tới chữ số cuối, từ cột `fixed`.
:::

::: exercise exr:f6-12-camouflage-claim {level=1 kind=context}
Một trang web cho xem một chương trình biến một con thằn lằn nâu thành xanh và đen bằng một quy tắc cho từng vảy. Trang ấy viết: "Mô phỏng cho thấy hoa văn giấu con thằn lằn khỏi mắt diều hâu." Nhiều nhất thì chương trình có thể cho thấy điều gì, và bạn sẽ phải quan sát gì để viết được câu này?
:::

::: exercise exr:f6-12-forty-snails {level=2 kind=estimation compute=true}
Đặt 40 con ốc lên tấm kính thay cho 20.

1. Thử các tỉ lệ xanh 1/2 và 1/3 bằng ước lượng của @sec:agents-that-walk-and-eat. Tỉ lệ nào có thể giữ nguyên?
2. Chạy chương trình với ốc bò và với ốc nhảy. Loại nào sẽ ở gần con số của bạn?
:::

::: exercise exr:f6-12-no-young {level=2 kind=derivation}
Mỗi bản trong $m$ bản sao mới của một gene lấy ngẫu nhiên một trong $m$ bản sao cũ.

1. Hãy chứng tỏ rằng một bản cũ cho trước không để lại bản sao mới nào với xác suất $\left(\frac{m-1}{m}\right)^m$.
2. Tính xác suất ấy với $m = 12$. Bạn chờ đợi bao nhiêu chữ trong các chữ từ a đến l mất đi ở thế hệ đầu tiên? Bao nhiêu chữ đã mất trong lần chạy với số mầm 1?
:::

::: exercise exr:f6-12-which-colour-wins {level=2 kind=data}
Sau 19 thế hệ, 30 chai của Buri chỉ còn biến thể trắng, và 28 chai chỉ còn biến thể cam [@buri1956]. Mỗi chai bắt đầu với 16 trong 32 bản sao cho mỗi loại.

1. Bao nhiêu phần của các chai đã ngã ngũ đi về màu cam, và quy tắc cho biến thể trung tính dự đoán tỉ lệ nào khi mọi chai đã ngã ngũ?
2. Một phòng nuôi ruồi thứ hai bắt đầu với 8 bản sao cam trong 32. Bạn chờ đợi gì sau một thời gian dài?
3. Các con số 28 và 30 ủng hộ điều gì, và chúng để ngỏ điều gì?
:::

::: exercise exr:f6-12-how-long {level=2 kind=data compute=true}
Một chương trình cho 10 000 quần thể chạy tới khi mọi bản sao đều bắt nguồn từ một bản sao lúc đầu, và đếm số thế hệ. Bảng cho biết số bản sao (`copies`), số thế hệ trung bình (`mean generations`), lần ngắn nhất (`shortest`) và lần dài nhất (`longest`).

```text file=examples/F6/c12sol3/session.txt region=run
$ go run .
copies  mean generations  shortest  longest
     6               9.7         2       54
    12              21.4         3      168
    24              45.1         7      244
    48              92.3        16      484
```

1. Thời gian trung bình tăng bao nhiêu lần khi số bản sao tăng gấp đôi? Hãy cho một ước tính thô về thời gian trung bình với 960 bản sao.
2. Với 12 bản sao, hãy so thời gian ngắn nhất và dài nhất với trung bình. Điều này nói gì về một báo cáo chỉ có một lần chạy?
3. Hãy viết chương trình ấy. Chương trình với các chữ cái có gần đủ mọi thứ bạn cần.
:::

::: exercise exr:f6-12-world-without-edges {level=2 kind=computation compute=true}
Trong một thế giới không có mép, cột cuối chạm vào cột đầu, và hàng cuối chạm vào hàng đầu. Một tàu lượn rời đi ở bên phải sẽ trở vào từ bên trái.

1. Với 6 cột, `(c + cols) % cols` cho gì khi `c` bằng $-1$, 3 và 6?
2. Hãy dùng nó để sửa `neighbours`. Vì sao bạn không còn cần `max` và `min`?
3. Sau bao nhiêu bước thì một tàu lượn trở về chỗ đầu tiên của nó trên 6 nhân 6 ô, và trên 10 nhân 10 ô? Hãy nói trước, rồi mới chạy.
:::

::: exercise exr:f6-12-lizard-skin {level=3 kind=computation compute=true}
Hãy tạo một tấm da có 40 nhân 40 vảy, lúc đầu mỗi vảy xanh hoặc đen với xác suất như nhau. Ở mỗi bước, một vảy đổi màu với xác suất 0,2 nếu hơn một nửa số hàng xóm cùng màu với nó, và với xác suất 0,01 nếu không. Các xác suất này là bịa ra.

1. Lúc đầu, bạn chờ đợi tỉ lệ trung bình của các hàng xóm cùng màu là bao nhiêu? Nó sẽ tăng hay giảm?
2. In tỉ lệ này sau 0, 1, 10 và 100 bước. In cả tấm da, và nhìn nó.
3. Hãy nêu ba điểm khác nhau giữa tấm da của bạn và da của một con thằn lằn.
:::

::: exercise exr:f6-12-generation-in-place {level=3 kind=data compute=true}
Một người bạn thấy dòng `next := make([]string, len(now))` trong chương trình với các chữ cái là lãng phí và viết `next := now`. Chúng tôi chạy cả hai chương trình trong 20 000 thế giới có 12 bản sao. Với slice mới, mỗi chỗ lúc đầu có từ 1 579 đến 1 728 lần thắng. Với `next := now`, chỗ 0 có 294 lần, chỗ 6 có 1 809 và chỗ 11 có 3 091.

1. Bạn chờ đợi con số nào cho mỗi chỗ nếu mọi bản sao có xác suất như nhau?
2. Vì sao chỗ đầu tiên thua đậm như thế? Hãy nghĩ xem ô nhớ 0 chứa gì khi bản sao cho chỗ 11 được rút.
3. Vì sao không ai thấy lỗi này trong một lần chạy, và bước nào của @alg:f6-12-unmeant-rule tìm ra nó?
:::

::: exercise exr:f6-12-two-copies {level=3 kind=derivation}
Thế giới nhỏ nhất có phiêu bạt có $m = 2$ bản sao, a và b.

1. Hãy liệt kê bốn cặp mà thế hệ sau có thể là. Trong bao nhiêu cặp có một chữ cái mất đi?
2. Gọi $T$ là số thế hệ trung bình cho tới khi còn một chữ cái. Hãy giải thích vì sao $T = 1 + \frac{1}{2} T$, và tìm $T$.
3. Ai đó đoán rằng thời gian trung bình vào khoảng $2(m - 1)$. Hãy thử lời đoán này với kết quả trên và với bốn giá trị trung bình của @exr:f6-12-how-long.
:::
