---
title: Những loài tảo quá nhỏ để nhìn thấy
source: content/B1-microbiology/12-the-other-small-life/04-algae-too-small-to-see.md
source_hash: "8c5f7bf0"
translator: agent:b1-ch12
reviewed_by: ""
---

Hãy dùng móng tay cạo lớp màng nâu trên một hòn đá dưới suối, rồi xoa nó giữa hai ngón tay. Nó trơn, và hơi giống cát mịn. Màu nâu là màu của những tế bào sống. Cát là thuỷ tinh, và chính các tế bào đã làm ra nó.

::: definition def:b1-12-diatom (Tảo cát) {lean="none: a name for a branch of the tree of life"}
**Tảo cát** là một thành viên của một nhánh tảo đơn bào sống trong một chiếc hộp bằng silica, chất làm nên thuỷ tinh. Chiếc hộp có hai nửa, và nửa này đậy lên nửa kia như nắp của một hộp thiếc.
:::

Tảo cát trôi nổi trong mọi biển và hồ, và phủ lên đá ướt và cát. Nhóm đầu tiên đọc hệ gene của một tảo cát đưa ra ước tính rằng chúng làm khoảng một phần năm toàn bộ việc cố định carbon dioxide trên Trái Đất [@armbrust2004]. Nếu lá cây làm hết công việc này, thì cứ năm chiếc lá sẽ có một chiếc là hộp thuỷ tinh.

## Chiếc hộp không lớn lên được

Thuỷ tinh không co giãn. Vậy một tế bào trong hộp thuỷ tinh phân chia thế nào? Hai nửa hộp tách ra một chút. Tế bào ở giữa chia đôi. Mỗi tế bào con giữ một nửa và làm nửa thứ hai cho nó, và nửa mới luôn nằm *bên trong* nửa cũ, như @fig:b1-12-diatom-boxes cho thấy. Vậy một tế bào con có chiếc hộp của mẹ. Tế bào con kia nhận nửa nhỏ hơn làm nắp, và hộp của nó hẹp hơn một chút.

::: figure fig:b1-12-diatom-boxes {fig=b1-12-diatom-boxes width=1 alt="Ô a: những chiếc hộp thuỷ tinh cắt dọc. Một chiếc hộp có nửa ngoài rộng và nửa trong hẹp hơn cho ra hai tế bào con. Một tế bào con rộng bằng mẹ và tế bào con kia hẹp hơn. Hàng tiếp theo có bốn chiếc hộp: một rộng nguyên, hai hẹp hơn một bậc, một hẹp hơn hai bậc. Các nửa mới được vẽ bằng màu. Ô b: một đường biểu diễn kích thước theo số lần phân chia, giảm từng bậc từ 67 xuống khoảng 42 micrômét, rồi nhảy lên khoảng 104 micrômét sau khi hai tế bào hợp lại."}
(a) Hai lần phân chia của một tảo cát, với các hộp được cắt mở. Nửa cũ màu xám và nửa mới có màu. (b) Kích thước của một dòng *Thalassiosira punctigera* qua nhiều lần phân chia, phác theo các chiều rộng đã đo. Thành hộp trong (a) được vẽ quá dày, và trục thời gian của (b) không có thang đo.
:::

Bây giờ hãy theo dõi một gia đình. Ở mỗi lần phân chia, một tế bào có một con cùng cỡ với nó và một con hẹp hơn một bậc $d$. Sau $n$ lần phân chia có $2^n$ tế bào. Tỉ lệ tế bào hẹp hơn $k$ bậc là tỉ lệ những dòng họ đã đi lối nhỏ $k$ lần trong $n$ lần. Bạn đã biết cách đếm này từ việc tung đồng xu: đó là [[binomial-distribution|phân phối nhị thức]]. Trung bình một tế bào đã đi lối nhỏ trong một nửa số lần phân chia, vì vậy chiều rộng trung bình giảm $d/2$ ở mỗi lần phân chia:

$$ \bar{w}_n = w_0 - \frac{n d}{2} $$

::: example ex:b1-12-four-divisions (Bốn lần phân chia của một chiếc hộp)
Hãy bắt đầu với một tảo cát rộng \qty{60}{\micro m}, và cho mỗi bậc là \qty{1}{\micro m}. Cả hai là những số đặt ra.

*Tế bào.* Sau bốn lần phân chia có $2^4 = 16$ tế bào.

*Chiều rộng.* Một tế bào đi lối nhỏ 0 lần, bốn tế bào đi một lần, sáu tế bào hai lần, bốn tế bào ba lần và một tế bào bốn lần. Vậy 1, 4, 6, 4 và 1 tế bào có chiều rộng 60, 59, 58, 57 và 56 micrômét.

*Trung bình.* Quy tắc cho $60 - 4 \times 1/2 = 58$ micrômét. Bảng số cân đối ở hai bên số 58, nên phép đếm khớp.
:::

Quy tắc này có từ thế kỉ mười chín. Nếu nó đúng, một gia đình tảo cát sẽ co dần về không. Phải có gì đó đưa nó trở lại.

::: evidence ev:b1-12-shrinking-clone (Tảo cát có nhỏ đi không, và chúng lớn trở lại bằng cách nào?)
*Câu hỏi.* Chiều rộng của một dòng có giảm qua nhiều lần phân chia không, và điều gì chấm dứt sự giảm ấy?

*Phương pháp.* Victor Chepurnov và các cộng sự nuôi các dòng của tảo cát *Thalassiosira punctigera*, mỗi dòng mọc từ một tế bào, và đo các chiếc hộp hết lần này đến lần khác [@chepurnov2006].

*Đối chứng.* Cũng các dòng ấy vào thời kì tế bào của chúng còn rộng.

*Kết quả.* Một dòng giảm từ khoảng \qty{67}{\micro m} xuống từ 37 đến 45. Khi ấy, và không sớm hơn, vài tế bào của nó biến thành trứng và tinh trùng. Tế bào hợp nhất rời lớp thuỷ tinh, phồng lên trong một lớp da mềm rồi làm một chiếc hộp mới, rộng. Ở 34 tế bào đầu tiên như thế, chiều rộng từ 83 đến \qty{124}{\micro m}, trung bình 104. Những dòng chỉ biết phân chia thì tiếp tục nhỏ đi rồi chết.

*Loại trừ.* Rằng các tế bào hẹp đi vì nước đã cạn chất dinh dưỡng. Các tế bào mới rộng ngay lập tức, trong cùng thứ nước ấy.

*Còn bỏ ngỏ.* Nghiên cứu không nói tế bào đo chiều rộng của chính nó bằng cách nào.
:::

Vậy ở đây sinh sản hữu tính có tác dụng thứ hai: nó trả lại kích thước. Tế bào phồng lên là tế bào duy nhất không phải lọt vào một chiếc hộp cũ.

Quy tắc là một mô hình. Năm 2024, Diede de Haan và các cộng sự theo dõi một loài khác, *Stephanopyxis turris*, trong hai năm và qua hàng nghìn tế bào. Các tế bào lớn nhỏ đi đúng như quy tắc nói. Nhưng dưới một chiều rộng nhất định chúng dừng lại, và giữ nguyên qua nhiều lần phân chia. Hoá ra vài phần của thành hộp có tính đàn hồi, nên một nửa mới có thể rộng bằng nửa cũ [@dehaan2024]. Quy tắc đúng ở nơi chiếc hộp cứng.

## Thử quy tắc bằng một đồng xu

::: lab lab:b1-12-boxes-that-shrink (Hai mươi gia đình hộp) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=20 people=none organisms="none" control="một đường luôn giữ nửa rộng, và một đường luôn giữ nửa hẹp"}
*Câu hỏi.* Sau mười lần phân chia, một tảo cát hẹp đi bao nhiêu, và các đường khác nhau đến đâu?

*Dự đoán của bạn.* Chiếc hộp bắt đầu ở \qty{40}{mm} và mỗi nửa hẹp nhỏ hơn \qty{1}{mm}. Hãy viết ra chiều rộng trung bình sau mười lần phân chia, và chiếc hộp hẹp nhất mà bạn chờ đợi trong hai mươi chiếc.

::: safety
Bài thực hành này không có vật liệu sống và không có gì sắc nhọn. Giấy bỏ vào thùng giấy thải.
:::

*Bạn cần.* Một đồng xu, giấy kẻ ô vuông khoảng \qty{5}{mm}, một bút chì và hai màu.

*Các bước.*

1. Vẽ một trục cho số lần phân chia, từ 0 đến 10, và một trục cho chiều rộng, từ 30 đến 40.
2. *Đối chứng.* Vẽ đường luôn giữ nửa rộng. Nó ở lại mức 40. Vẽ đường luôn giữ nửa hẹp. Nó kết thúc ở 30. Mọi đường khác phải chạy giữa hai đường này. Nếu một đường không như vậy, bạn đã nhầm ở đâu đó.
3. Theo dõi một tế bào con. Tung đồng xu. Mặt ngửa nghĩa là nó nhận nửa rộng, và chiều rộng giữ nguyên. Mặt sấp nghĩa là nửa hẹp, và chiều rộng giảm một.
4. Tung mười lần và vẽ đường ấy.
5. Làm như vậy cho hai mươi đường.
6. Đếm xem có bao nhiêu đường kết thúc ở mỗi chiều rộng, và vẽ các số đếm thành cột. Tính trung bình của chúng.

*Từ các đường đến câu trả lời.* Mô hình cho trung bình là 35. Với hai mươi đường, trung bình của bạn thường nằm cách số ấy không quá khoảng 0,7. Hãy so hình dạng của các cột với các số 1, 4, 6, 4, 1 của ví dụ.

*Điều gì có thể sai.* Trong một gia đình thật, các đường có chung những lần phân chia đầu, nên chị em thì giống nhau. Và một tế bào nhận nửa hẹp có thể phân chia chậm hơn chị em của nó. Đồng xu không nói gì về điều ấy.
:::

## Kẻ nhỏ nhất có nhân

*Ostreococcus tauri*, một tảo lục từ một đầm phá ở Pháp, là một hạt đậu dẹt rộng từ một đến hai micrômét. Gregory Henderson, Lu Gan và Grant Jensen làm đông nguyên cả tế bào trong chớp mắt rồi xoay chúng trong chùm tia của một kính hiển vi điện tử. Thể tích trung bình của chúng là \qty{0.91}{\micro m^3} [@henderson2007].

Như vậy là ít hơn thể tích của một *E. coli*. Thế mà trong đó vẫn có một nhân, một lục lạp chiếm khoảng một nửa tế bào, một ti thể và một thể Golgi. Hệ gene có 12,6 triệu cặp base, xấp xỉ hệ gene của nấm men làm bánh mì [@derelle2006]. Vậy "nhân thực" không có nghĩa là "to". Mỗi bộ phận một cái là đủ để sống.

Giữa hai cực này có hàng nghìn loại. Một số loài phủ mình bằng những tấm vôi tròn, như *Emiliania huxleyi*. Khi nở rộ, nó làm biển trắng như sữa trên hàng trăm nghìn kilômét vuông, và vệ tinh nhìn thấy được [@read2013]. Những tấm vôi của họ hàng nó đã chìm xuống suốt hàng triệu năm và thành đá phấn. Bạn có thể viết bảng bằng chúng.

## Không phải những cây nhỏ

[[phytoplankton>|Thực vật phù du]] là tất cả những gì trôi nổi và sống nhờ ánh sáng. Trong một năm, các tế bào này cùng nhau cố định khoảng chừng ấy carbon như mọi thực vật trên cạn [@field1998]. Một số loài làm ra những chất độc với cá và với người. Vì thế các cơ quan công cộng kiểm tra trai sò và đóng cửa bãi biển khi có một đợt nở rộ như thế.

Chúng có phải là thực vật không? *Ostreococcus* là anh em họ của thực vật, vì cả hai đến từ cùng một bữa ăn đầu tiên: một tổ tiên đã nuốt một vi khuẩn lam và giữ nó lại (Tập C1 gọi việc này là [[endosymbiosis|nội cộng sinh]]). Tảo cát thì không. Tổ tiên của nó không có lục lạp. Một trong số đó đã nuốt một *tảo* và giữ lại tảo ấy, cùng với cả lục lạp. Vậy từ "tảo" cũng như từ "nấm men". Nó gọi tên một lối sống mà người ta đi tới bằng vài con đường [@burki2020]. Những kẻ làm ra oxygen lâu đời nhất, vi khuẩn lam, là vi khuẩn (Chương 11, Một vòng qua các vi khuẩn).

::: check chk:b1-12-which-daughter
Một tảo cát phân chia. Tế bào con nào rộng bằng mẹ: tế bào nhận nửa ngoài, hay tế bào nhận nửa trong? Vì sao?
:::

::: check chk:b1-12-a-wide-stranger
Trong một dòng mà mọi chiếc hộp đều rộng từ 38 đến \qty{42}{\micro m}, bạn thấy một chiếc hộp rộng \qty{101}{\micro m}. Điều gì có lẽ đã xảy ra?
:::

::: check chk:b1-12-coin-and-cell
Đồng xu cho bạn một chiều rộng trung bình giảm mãi. Đồng xu bỏ qua phát hiện nào của năm 2024?
:::
