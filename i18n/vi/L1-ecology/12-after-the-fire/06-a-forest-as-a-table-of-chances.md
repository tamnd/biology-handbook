---
title: Khu rừng là một bảng xác suất
source: content/L1-ecology/12-after-the-fire/06-a-forest-as-a-table-of-chances.md
source_hash: "6df6dd24"
translator: agent:l1-ch12
reviewed_by: ""
---

Một cây bạch dương già đổ xuống trong rừng, và ánh sáng rọi qua lỗ trống. Những cây nhỏ đã đứng dưới nó trong bóng râm, và một trong số chúng sẽ lấp lỗ trống ấy. Bạn không nói được là cây nào. Nhưng nếu nhìn những cây non dưới một trăm cây già, bạn nói được các xác suất nằm ở đâu. Khoảng năm 1970, vài nhà sinh thái học thấy rằng chừng ấy đủ để cho một khu rừng đi tới trên giấy [@waggoner1970; @horn1974].

Bây giờ ta làm việc đó với một khu rừng nhỏ có ba loài. Mọi con số trong phần này là một ví dụ với số bịa ra.

## Cái bảng

Hãy đọc mỗi hàng như thế này: trong mười chỗ hiện có một cây bạch dương, ở thế hệ sau ba chỗ sẽ có bạch dương, năm chỗ có sồi và hai chỗ có dẻ gai. Một chỗ là mặt đất dưới một cây.

| Cây đứng ở đó bây giờ | Sau là bạch dương | Sau là sồi | Sau là dẻ gai | Tổng số chỗ |
| --- | --- | --- | --- | --- |
| Bạch dương | 3 | 5 | 2 | 10 |
| Sồi | 2 | 3 | 5 | 10 |
| Dẻ gai | 1 | 1 | 8 | 10 |

Cây bạch dương con cần ánh sáng, và ít cây lớn lên được dưới một cây bạch dương. Cây dẻ gai con sống lâu trong bóng râm, nên sau dẻ gai phần lớn lại là dẻ gai.

Bây giờ hãy bắt đầu sau một đám cháy. Cả 100 chỗ đều có bạch dương. Sau một thế hệ, 30 chỗ có bạch dương, 50 có sồi và 20 có dẻ gai. Ở bước tiếp theo, bạn đi qua ba nhóm, hết nhóm này đến nhóm kia.

| Từ | Số chỗ | Sau là bạch dương | Sau là sồi | Sau là dẻ gai |
| --- | --- | --- | --- | --- |
| Bạch dương | 30 | 9 | 15 | 6 |
| Sồi | 50 | 10 | 15 | 25 |
| Dẻ gai | 20 | 2 | 2 | 16 |
| Cộng lại | 100 | 21 | 32 | 47 |

::: check chk:l1-12-third-generation
Hãy tự làm bước thứ ba. Bắt đầu với 21 bạch dương, 32 sồi và 47 dẻ gai, rồi viết một bảng giống như trên. Được phép có phần lẻ của một chỗ: hãy đọc chúng như trung bình của nhiều khu rừng như thế.
:::

## Hai điểm xuất phát, một điểm cuối

@fig:l1-12-forest-table cho thấy tám bước, một lần từ một khu rừng bạch dương và một lần từ một khu rừng dẻ gai.

::: figure fig:l1-12-forest-table {fig=l1-12-forest-table width=1 alt="Hai đồ thị cạnh nhau, mỗi đồ thị cho số chỗ trên 100 theo thế hệ từ 0 đến 8, với một đường cho bạch dương, một cho sồi và một cho dẻ gai. Ô a, bắt đầu toàn bạch dương: bạch dương giảm từ 100 xuống 30, 21 rồi khoảng 15, sồi lên 50 rồi xuống khoảng 20, dẻ gai tăng từ 0 lên 65. Ô b, bắt đầu toàn dẻ gai: dẻ gai giảm từ 100 xuống 80, 71 rồi khoảng 65, bạch dương tăng từ 0 lên 10 rồi khoảng 15, sồi tăng từ 0 lên 10 rồi khoảng 20. Từ thế hệ thứ năm trở đi hai đồ thị trông gần như giống hệt nhau."}
Cùng một bảng xác suất từ hai điểm xuất phát khác nhau (ví dụ với số bịa ra). Sau năm thế hệ, nhìn các tỉ lệ thì khó mà nói khu rừng đã bắt đầu thế nào.
:::

Đây là câu trả lời cho câu hỏi thứ ba trong phần tiên đoán: không khu nào có nhiều bạch dương hơn. Cả hai khu rừng kết thúc với 15 bạch dương, 20 sồi và 65 dẻ gai. Hãy nhìn khoảng cách giữa chúng về bạch dương: 100 lúc bắt đầu, rồi 20, 8 và 3,2. Mỗi bước làm nó nhỏ đi.

::: example ex:l1-12-steady-mix (Vì sao hỗn hợp dừng ở 15, 20 và 65)
Hãy đưa hỗn hợp 15, 20, 65 vào bảng một lần nữa, và đếm xem một thế hệ sau ai đứng ở đâu.

- Bạch dương: $15 \times 0.3 + 20 \times 0.2 + 65 \times 0.1 = 4.5 + 4 + 6.5 = 15$.
- Sồi: $15 \times 0.5 + 20 \times 0.3 + 65 \times 0.1 = 7.5 + 6 + 6.5 = 20$.
- Dẻ gai: $15 \times 0.2 + 20 \times 0.5 + 65 \times 0.8 = 3 + 10 + 52 = 65$.

Ra đúng những con số ấy. Ở thế hệ nào cây vẫn chết. Chỉ các tỉ lệ là đứng yên.
:::

::: model mod:l1-12-replacement (Một khu rừng của những sự thay thế) {lean="none: a numerical example with a fixed table, worked by hand"}
Hãy chia mặt đất thành những chỗ, mỗi chỗ một cây. Ở mỗi thế hệ, cây của mỗi chỗ được thay, và xác suất của mỗi loài chỉ phụ thuộc vào loài đang đứng ở đó. Bảng xác suất giữ nguyên qua mọi thế hệ.

*Điều gì theo sau.* Nếu loài nào cũng có thể theo sau loài nào (trong bảng không có số không), và các xác suất không đổi, thì các tỉ lệ đi về một hỗn hợp ổn định, bất kể điểm xuất phát.

*Điều nó bỏ qua.* Láng giềng, tuổi của cây, đất, sự xuất hiện của một loài không có trong bảng, và mọi sự kiện tác động lên nhiều chỗ cùng lúc.
:::

## Cái bảng coi điều gì là đương nhiên

"Bất kể điểm xuất phát" nghe như câu trả lời cho câu hỏi của chương này: khu rừng luôn trở lại. Nhưng mô hình nói thế vì chính ta đã đặt điều đó vào: một thế giới có xác suất cố định thì quên quá khứ của nó. Những nơi có thật thì nhớ. Broadbalk và Geescroft khác nhau về đất, nên cũng khác nhau về xác suất của tần bì và sồi.

Điều gì sẽ cho thấy mô hình sai với một khu rừng? Hãy lập bảng từ những cây non dưới các cây già, và tiên đoán tỉ lệ của thế hệ sau. Rồi so với một lần đếm về sau, hoặc với những bản ghi cũ. Nếu các tỉ lệ lệch nhiều hơn mức ngẫu nhiên cho phép, ít nhất một trong các giả định không đúng. Khớp tốt cũng không chứng minh được mô hình: những bảng khác có thể cho cùng các tỉ lệ ấy.

Hãy thử cả điều một đám cháy làm. Cho lửa ở mỗi thế hệ đốt một phần năm số chỗ và biến chúng thành bạch dương. Khi đó hỗn hợp ổn định là một hỗn hợp khác, với khoảng 36 bạch dương, 23 sồi và 41 dẻ gai. Vậy một khu rừng nhiều bạch dương không nhất thiết đang "trên đường" đi đến đâu. Có thể nó đang ở chỗ mà các đám cháy giữ nó lại.

::: lab lab:l1-12-forest-by-lot (Cho một khu rừng chạy bằng mười mẩu giấy) {kind=activity kit=kitchen hazard=0 minutes=40 days=1 replicates=2 people=none control="a second forest with the same table and the other start"}
*Câu hỏi.* Một khu rừng nhỏ có kết thúc ở 15, 20 và 65 trên một trăm không?

*Dự đoán của bạn.* Với 20 chỗ, hỗn hợp ổn định là 3 bạch dương, 4 sồi và 13 dẻ gai. Ở thế hệ thứ sáu, khu rừng của bạn sẽ lệch khỏi các số này bao nhiêu?

*Cách làm.* Đánh số mười mẩu giấy từ 0 đến 9 và bỏ vào một chiếc cốc. Vẽ 20 ô thành một hàng và viết B, nghĩa là bạch dương, vào mỗi ô. Với mỗi ô, hãy rút một mẩu giấy, đọc ra cây tiếp theo rồi bỏ mẩu giấy lại. Bạch dương cho bạch dương với số 0 đến 2, sồi với 3 đến 7 và dẻ gai với 8 và 9. Sồi cho bạch dương với 0 và 1, sồi với 2 đến 4 và dẻ gai với 5 đến 9. Dẻ gai cho bạch dương với 0, sồi với 1 và dẻ gai với 2 đến 9. Viết hàng mới dưới hàng cũ. Làm sáu thế hệ. Rồi làm lại như thế với một hàng bắt đầu bằng dẻ gai.

*Điều có thể sai.* Nếu các mẩu giấy khác cỡ nhau thì ngón tay của bạn chọn. Hãy gấp chúng giống nhau.
:::

::: check chk:l1-12-stands-still
Trong hỗn hợp ổn định, tỉ lệ bạch dương ở thế hệ nào cũng là 15. Như thế có nghĩa là vẫn 15 chỗ ấy luôn có bạch dương không? Hãy dùng bảng để nói trong 15 chỗ này có bao nhiêu chỗ vẫn có bạch dương sau một thế hệ.
:::
