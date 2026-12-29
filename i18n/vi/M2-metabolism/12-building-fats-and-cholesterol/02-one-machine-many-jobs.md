---
title: Một cỗ máy, nhiều việc
source: content/M2-metabolism/12-building-fats-and-cholesterol/02-one-machine-many-jobs.md
source_hash: "0fa56acc"
translator: agent:m2-ch12
reviewed_by: ""
---

Hãy nghĩ tới một xưởng mộc có năm bàn thợ và một cái ghế đang làm dở. Bạn có thể khiêng ghế từ bàn này sang bàn khác qua một cái sân đông người. Hoặc bạn treo nó lên một cần cẩu đứng ở giữa và quay được. Tế bào động vật có cái cần cẩu ấy.

Ở người, lợn và ngỗng, mọi dụng cụ để làm một acid béo nằm trên một mạch protein, và hai mạch như thế hợp thành một enzyme. Ở lợn, một mạch có 2 512 amino acid và khối lượng khoảng 272 000. Ở phần lớn vi khuẩn, cũng các dụng cụ ấy là những protein nhỏ riêng lẻ, và chúng làm cùng các bước theo cùng thứ tự [@nelson2021].

::: definition def:m2-12-fatty-acid-synthase (Enzyme tổng hợp acid béo) {lean="none: a term of biochemistry"}
**Enzyme tổng hợp acid béo** là enzyme xây một acid béo dài từ acetyl-CoA và malonyl-CoA với electron của NADPH. Ở động vật nó là một mạch protein lớn có nhiều trung tâm hoạt động, và nó làm việc theo cặp.
:::

## Một vòng: nối, rồi lấy đi một oxygen

Sau bước nối của Mục 1, carbon thứ ba của mạch có một liên kết đôi với oxygen. Trong một acid béo, nó có hai nguyên tử hydrogen và không có oxygen. Ba bước nhỏ dẫn từ dạng này tới dạng kia. @mech:m2-12-one-round và @fig:m2-12-cycle-strip cho thấy vòng ấy.

::: mechanism mech:m2-12-one-round (Một vòng của enzyme tổng hợp)
1. *Nối.* Hai carbon từ malonyl-CoA vào đầu acid, và một carbon dioxide rời đi. Mạch có một oxygen ở carbon thứ ba.
2. *Electron, cặp thứ nhất.* NADPH cho carbon này một hydride, và oxygen thành một nhóm OH.
3. *Nước ra.* Nhóm OH rời đi cùng một nguyên tử hydrogen của carbon bên cạnh. Một liên kết đôi ở lại giữa carbon thứ hai và carbon thứ ba.
4. *Electron, cặp thứ hai.* Một NADPH thứ hai làm đầy liên kết đôi. Mạch lại trơn, và dài thêm hai carbon.

::: figure fig:m2-12-cycle-strip {fig=m2-12-cycle-strip width=1 panels=4 alt="Bốn khung với đầu của một mạch treo trên lưu huỳnh. Một: carbon thứ ba có liên kết đôi với oxygen. Hai: oxygen là một nhóm OH. Ba: nước đã rời đi, và có một liên kết đôi giữa hai nguyên tử carbon. Bốn: liên kết ấy là liên kết đơn."}
Mỗi bước thay đổi điều gì ở đầu mạch. Suốt thời gian ấy mạch treo trên lưu huỳnh.
:::
:::

Rồi vòng lại bắt đầu. Mạch khởi đầu với hai carbon và mỗi vòng nhận thêm hai, nên mười sáu carbon cần bảy vòng: $2 + 7 \times 2 = 16$. Sau đó dụng cụ cuối cùng dùng nước cắt mạch khỏi lưu huỳnh. Sản phẩm thường gặp nhất là palmitate, một [[fatty-acid]] có mười sáu nguyên tử carbon và không có liên kết đôi nào.

Bạn đã biết từng loại phản ứng ấy từ Tập F3: một phản ứng ngưng tụ Claisen, một lần [[hydride-transfer]], sự mất nước, rồi lại một lần chuyển hydride. Điều đặc biệt là cách bốn phản ứng được giữ bên nhau.

::: check chk:m2-12-which-carbon-has-oxygen
Một chất thuốc chặn bước lấy nước ra. Lúc ấy thứ gì treo trên enzyme tổng hợp, và ở vòng đầu nó có bao nhiêu nguyên tử carbon?
:::

## Bảng cân đối của một palmitate

::: example ex:m2-12-balance-of-palmitate (Tám mảnh, bảy ATP, mười bốn NADPH)
*Các mảnh.* Mười sáu nguyên tử carbon cần $16/2 = 8$ nhóm acetyl. Một nhóm mở đầu mạch y như nó có. Bảy nhóm kia trước hết thành malonyl-CoA.

*ATP.* Một cho mỗi malonyl-CoA: 7.

*NADPH.* Hai trong mỗi vòng, và có bảy vòng: $2 \times 7 = 14$.

*Carbon dioxide.* Bảy được gắn vào và bảy rời đi.

*Nước.* Bảy rời đi, mỗi vòng một, và một được dùng để cắt mạch ra: tính chung là sáu từ enzyme tổng hợp.

*Cộng lại.* 8 acetyl-CoA + 7 ATP + 14 NADPH + 6 H⁺ + H₂O → palmitate + 8 coenzyme A + 7 ADP + 7 phosphate + 14 NADP⁺

Điện tích ở đây là điện tích ở pH 7, không tính magnesium. Một chương trình nhỏ đã kiểm tra từng nguyên tử và từng điện tích.

*Cách thứ hai để ra 14.* Tám phân tử acid acetic, C₂H₄O₂, chứa C₁₆H₃₂O₁₆. Acid palmitic là C₁₆H₃₂O₂. Vậy 14 nguyên tử oxygen phải đi. Lấy một oxygen ra dưới dạng nước cần hai electron, tức là một NADPH: 14.
:::

Làm chất béo nghĩa là lấy oxygen ra và đưa electron vào. Vì thế khi nó bị đốt, có nhiều năng lượng trở lại đến vậy.

::: check chk:m2-12-balance-of-fourteen
Một số acid béo trong sữa có mười bốn nguyên tử carbon. Một acid như thế cần bao nhiêu acetyl-CoA, ATP và NADPH, tính từ acetyl-CoA trong bào tương?
:::

## Đi dạo qua cỗ máy

Năm 2008 Timm Maier, Marc Leibundgut và Nenad Ban công bố cấu trúc của enzyme tổng hợp ở lợn, dựng từ tia X chiếu qua một tinh thể [@maier2008]. @fig:m2-12-synthase được vẽ từ các toạ độ của nó.

::: figure fig:m2-12-synthase {fig=m2-12-synthase width=1 alt="Enzyme tổng hợp acid béo của lợn, vẽ bằng một đường đi dọc hai mạch, một mạch màu mận và một mạch xám. Chúng trông như một chữ thập rộng với phần eo hẹp. Trên nửa màu mận, năm đĩa đánh số ghi các trung tâm hoạt động, và mũi tên dẫn từ 1 tới 2, lên 3, 4 và 5, rồi về lại 2. Một quả cầu đứt nét với một cánh tay ngắn treo cạnh số 3. Một vạch cho thấy năm nanômét."}
Enzyme tổng hợp acid béo của lợn, vẽ từ mục 2VZ8 [@maier2008]. Mỗi đĩa đánh số nằm ở chỗ của một trung tâm hoạt động, và các mũi tên cho thấy đường đi của mạch đang dài ra. Phần mang cùng cánh tay của nó cử động quá nhiều nên không thấy được trong tinh thể, vì vậy đó là hình phác hoạ.
:::

Cả enzyme rộng khoảng 19 nanômét và cao 15 nanômét, tức là rộng gấp bốn đến năm lần bề dày của màng tế bào. Nó có hai nửa, và mỗi nửa có buồng phản ứng riêng ở bên cạnh.

Bây giờ hãy đi theo mạch trên nửa màu mận.

- *Chỗ 1, chỗ nạp.* Nó nhận hai carbon (lúc đầu từ acetyl-CoA, về sau là ba carbon từ malonyl-CoA) và đặt chúng lên phần mang.
- *Chỗ 2, chỗ nối.* Mạch đang dài ra chờ ở đây, trên lưu huỳnh của một cysteine. Phần mang tới với mảnh mới, và hai thứ được nối lại. Từ lúc này mạch treo trên phần mang.
- *Chỗ 3* cho cặp electron thứ nhất, *chỗ 4* lấy nước ra, và *chỗ 5* cho cặp thứ hai.
- Rồi mạch được đặt lại lên chỗ 2, và phần mang rảnh để nạp tiếp.

Cái gì mang nó đi? Một phần nhỏ tròn của enzyme, gọi là *phần mang acyl*. Nó giữ mạch trên một nguyên tử lưu huỳnh ở đầu một cánh tay mảnh. Cánh tay này là cùng một phân tử với đoạn cuối của coenzyme A (Tập M1, Những kẻ trợ giúp). Vậy mạch không bao giờ bơi tự do. Nó treo trên một [[thioester]] từ bước đầu tới bước cuối.

## Cánh tay biết quay

Cánh tay phải với xa bao nhiêu? Nó dài khoảng 1,8 nanômét. Một sợi protein lỏng lẻo buộc phần mang vào phần còn lại, và cho thêm tới 3,5 nanômét. Vậy lưu huỳnh của nó với tới được những chỗ cách điểm buộc sợi khoảng 5,5 nanômét [@brignole2009].

Giờ hãy lấy thước ra. Từ mẩu mạch cuối cùng mà tinh thể cho thấy trước sợi ấy, tới chỗ 3 là 2,3 nanômét, tới chỗ 4 là 3,0 và tới chỗ 5 là 5,4. Cả ba đều trong tầm với, chỗ cuối thì ở sát mép. Nhưng tới chỗ 2 là 6,2 và tới chỗ 1 là 6,1. Cánh tay ngắn quá. Ở tư thế trong tinh thể, cỗ máy không làm việc được, vậy phải có thứ gì đó uốn đi.

::: evidence ev:m2-12-the-machine-bends (Cỗ máy có uốn không?)
*Câu hỏi.* Phần mang phải tới được cả năm chỗ. Sợi dây giãn ra, hay cả enzyme đổi hình dạng?

*Phương pháp.* Edward Brignole, Stuart Smith và Francisco Asturias trải enzyme tổng hợp của chuột cống lên một tấm màng mỏng và chụp hàng nghìn phân tử riêng lẻ bằng kính hiển vi điện tử [@brignole2009].

*Đối chứng.* Họ so enzyme lúc nghỉ với enzyme được cho các mảnh để làm việc, và với những enzyme đột biến có một chỗ không hoạt động.

*Kết quả.* Không phải phân tử nào cũng trông như trong tinh thể. Góc giữa phần trên và phần dưới thay đổi tới khoảng 25 độ, và hai phần xoay so với nhau 80 đến 100 độ. Khi có mảnh để làm việc, nhiều phân tử hơn có một buồng mở rộng và buồng kia khép lại.

*Loại trừ.* Một cái khung cứng với một phần mang lo hết mọi chuyến đi.

*Còn bỏ ngỏ.* Cần xoay bao nhiêu? Năm 2025, ảnh của enzyme người đang làm việc cho thấy phần trên xoay tới 90 độ [@schultz2025]. Cùng năm ấy, một nhóm khác thấy rằng bước nối không cần một cú xoay lớn [@choi2025].
:::

::: lab lab:m2-12-open-a-synthase (Mạch phải quay xa bao nhiêu?) {kind=data data=pig-synthase minutes=45}
*Câu hỏi.* Các trung tâm hoạt động của enzyme lợn cách nhau bao xa, và trong một vòng đầu mạch đi được bao xa?

*Dự đoán của bạn.* Hãy xem lại điều bạn đã viết ở phần "Dự đoán". Rồi đoán xem hai chỗ nào trong năm chỗ nằm gần nhau nhất.

*Các bước.*

1. *Với một cây bút chì.* Bảng cho vị trí của một nguyên tử ở mỗi chỗ của mạch A, tính bằng ångström (10 ångström là 1 nanômét). Để có một khoảng cách, hãy lấy các hiệu theo x, y và z, bình phương chúng, cộng các bình phương rồi khai căn. Làm như thế cho chỗ 2 và 3, và cho chỗ 3 và 4.
2. *Với một trình xem.* Mở mục 2VZ8 trong một trình xem miễn phí trên mạng, ví dụ Mol* ở Protein Data Bank. Tìm các gốc amino acid của bảng trong mạch A, và đo cũng những khoảng cách ấy ở đó.
3. Đo ba khoảng còn lại: 4 tới 5, 5 tới 2 và 2 tới 1. Rồi làm như vậy cho mạch B, có các nguyên tử nằm trong tệp `sites.csv`.

| Chỗ | Gốc amino acid | Nguyên tử | x | y | z |
| --- | --- | --- | --- | --- | --- |
| 1, nạp | serine 581 | OG | 91,3 | 45,6 | 69,0 |
| 2, nối | cysteine 161 | SG | 25,7 | 77,7 | 47,3 |
| 3, electron thứ nhất | tyrosine 2034 | OH | 88,0 | 117,7 | 79,5 |
| 4, lấy nước ra | histidine 878 | NE2 | 60,6 | 118,1 | 59,1 |
| 5, electron thứ hai | threonine 1654 | OG1 | 43,6 | 148,4 | 76,3 |

*Từ số đo đến câu trả lời.* Từ 2 tới 3 các hiệu là 62,3, 40,0 và 32,2. Bình phương của chúng cộng lại được khoảng 6 518, và căn bậc hai là 81 ångström. Bạn cũng sẽ thấy 34 từ 3 tới 4, 39 từ 4 tới 5, 78 từ 5 về 2, và 76 từ 2 tới 1. Vậy chỗ 3 và 4 nằm gần nhau nhất, và cả năm khoảng cách bằng một đến hai lần bề dày của một lớp màng.

*Điều gì có thể sai.* Một nguyên tử đứng thay cho cả một chỗ. Đường thẳng có thể chạy xuyên qua protein, nên đường đi thật dài hơn. Và mạch B, cũng là protein ấy, cho các giá trị lệch tới khoảng 7 ångström. Vậy các con số đúng tới nanômét, không đúng tới ångström.
:::

Từ chỗ 2 qua 3, 4 và 5 rồi về lại 2, một vòng đưa mạch đi khoảng 23 nanômét trong enzyme. Sau bảy vòng, con số ấy thành khoảng 160. Palmitate làm xong dài khoảng 2 nanômét, vậy nó đã được mang đi xa chừng tám mươi lần chiều dài của chính nó, và không lần nào bị buông ra.

::: check chk:m2-12-half-dead-pair
Trong một mạch của một cặp, chỗ nối bị một đột biến phá hỏng, và trong mạch kia là chỗ nạp. Giả sử một cặp như thế vẫn làm ra chất béo. Phần mang của một nửa phải làm được điều gì?
:::

Cỗ máy này làm chất béo trong bào tương, và những enzyme khác đốt chất béo trong chất nền. Điều gì giữ cho tế bào không làm cả hai cùng một lúc?
