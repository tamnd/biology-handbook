---
title: Bốn trạm dừng của electron
source: content/M2-metabolism/07-the-respiratory-chain/02-four-stops-for-electrons.md
source_hash: "6c099ee8"
translator: agent:m2-ch07
reviewed_by: ""
---

Ở một nhà ga, bạn có thể tìm ra thứ tự các ga mà không cần bản đồ. Hãy chặn đường ray ở một chỗ nào đó, và xem tàu dồn lại ở đâu. Trước chỗ chặn, sân ga nào cũng đầy. Sau chỗ chặn, sân ga nào cũng trống.

Chuỗi chất mang có thể đọc theo cùng một cách. Chất mang có electron là đầy, không có electron là rỗng, và ánh sáng phân biệt được hai trường hợp ấy.

## Xếp thứ tự năm chất mang

Bạn có ti thể với thừa nhiên liệu và oxygen. Người ta biết ba chất độc, mỗi chất cắt chuỗi ở một chỗ. Sau mỗi lần cắt, bạn nhìn năm chất mang. @fig:m2-07-order-puzzle cho thấy những gì bạn thấy.

::: figure fig:m2-07-order-puzzle {fig=m2-07-order-puzzle width=1 alt="Một bảng với năm chất mang xếp theo bảng chữ cái: cytochrome a, cytochrome b, cytochrome c, NADH, ubiquinone. Ba hàng ứng với ba chỗ cắt. Chỗ cắt 1: NADH đầy, bốn chất kia rỗng. Chỗ cắt 2: cytochrome b, NADH và ubiquinone đầy, cytochrome a và c rỗng. Chỗ cắt 3: cả năm đều đầy. Bên dưới, năm ô trống xếp hàng, nối nhau bằng mũi tên, đang chờ câu trả lời."}
Dấu đặc là đang giữ electron, dấu rỗng là không giữ. Các chất mang đứng theo thứ tự bảng chữ cái. Kiểu đầy và rỗng này được vẽ theo điều mà chuỗi dự đoán. Hãy chép năm ô trống ra và điền vào.
:::

::: check chk:m2-07-solve-the-order
Hãy cầm bút chì trước khi đọc tiếp.

1. Chất mang nào đứng đầu, trước cả ba chỗ cắt?
2. Hai chất mang nào nằm giữa chỗ cắt 1 và chỗ cắt 2?
3. Hai chất nào nằm sau chỗ cắt 2? Chỗ cắt 3 nằm ở đâu?
4. Các chỗ cắt để lại hai cặp mà bạn chưa biết thứ tự. [[biochemical-standard-potential|Thế điện cực chuẩn]] ở pH 7, tính bằng vôn, là: ubiquinone +0,045, cytochrome *b* +0,077, cytochrome *c* +0,254, cytochrome *a* +0,29 [@nelson2021]. Bạn chọn thứ tự nào cho mỗi cặp, và bạn chắc tới đâu?
:::

Bạn có ra NADH, ubiquinone, *b*, *c*, *a* không? Các chỗ cắt cho ta từng khối, nhưng không cho thứ tự bên trong một khối. Các thế thì cho một thứ tự không chắc chắn. Ubiquinone và *b* chỉ cách nhau 0,03 vôn, và ở ti thể thực vật hai giá trị ấy gần như bằng nhau [@urban1969]. Trong tế bào, tỉ số giữa đầy và rỗng làm mỗi giá trị xê dịch (Chương 3, Các chất mang electron). Vì vậy cần thêm một loại bằng chứng thứ ba.

## Chất nào rỗng trước?

Vào thập niên 1950, Britton Chance và cộng sự ở Philadelphia theo dõi vạch của từng cytochrome bằng một máy đo ánh sáng, trong một giây và ngắn hơn nữa [@chance1956]. Họ cũng tìm ra quy tắc của câu đố ở trên, và gọi chỗ nằm giữa đầy và rỗng là điểm giao [@chance1958].

Bây giờ bạn có thể hỏi một điều mới. Hãy để một chuỗi thiếu oxygen đầy lên. Rồi bơm oxygen vào thật nhanh. Chất mang đứng sát oxygen phải rỗng trước, rồi tới chất đứng trước nó, và cứ thế ngược dần lên đầu hàng.

::: evidence ev:m2-07-who-empties-first (Vạch nào mờ trước?)
*Câu hỏi.* Khi oxygen tới, các cytochrome cho electron đi theo thứ tự nào?

*Phương pháp.* Bayard Storey lấy ti thể từ cây mầm đậu xanh. Chúng được cho succinate mà không có oxygen, tới khi mọi cytochrome đều đầy. Rồi oxygen được trộn vào, và ánh sáng có bước sóng chọn sẵn cho thấy từng cytochrome [@storey1969].

*Đối chứng.* Tất cả được theo dõi trong cùng một mẻ ti thể với cùng một nhiên liệu.

*Kết quả.* Một nửa của hai cytochrome *c* đã rỗng sau khoảng 2 và 3 mili giây. Các cytochrome *b* cần lâu hơn: một chất khoảng 8 mili giây và một chất khác từ 15 tới 35. Chất thứ ba mất nửa giây.

*Loại trừ.* Một chuỗi mà trong đó *b* đứng gần oxygen hơn *c*.

*Còn bỏ ngỏ.* Cytochrome *b* chậm cần tới nửa giây, quá lâu đối với một trạm trên đường chính. Nó đứng ở đâu?
:::

Vậy là ba loại bằng chứng khớp nhau: các thế, các chỗ cắt và các khoảng thời gian.

## Đi dọc chuỗi cùng một cặp electron

Giờ hãy đi theo hai electron, trong @fig:m2-07-electron-strip.

::: mechanism mech:m2-07-one-pair (Từ NADH tới nước)
1. NADH tới cánh tay của phức hệ I trong chất nền. Nó trao cùng lúc hai electron, dưới dạng hydride, cho một [[flavin|flavin]] tên là FMN. Từ đó chúng đi nối nhau dọc theo một dãy cụm nhỏ gồm sắt và lưu huỳnh, xuống tới màng. Dãy ấy dài 7,3 nanômét, tính từ flavin tới cụm cuối cùng [@guo2017].
2. Ở cuối dãy, một ubiquinone nhận cả hai electron cùng hai proton và thành ubiquinol. Nó rời đi trong lớp dầu của màng cho tới khi gặp phức hệ III.
3. Phức hệ III tách đôi cặp electron [@sarewicz2021]. Nó trao từng electron một, vì cytochrome *c* có một haem và chỉ mang được một. Vậy là hai cytochrome *c* rời đi, chất này sau chất kia.
4. Phức hệ IV gom bốn electron từ bốn cytochrome *c*. Với chúng, nó biến một O₂ và bốn proton thành hai phân tử nước.

::: figure fig:m2-07-electron-strip {fig=m2-07-electron-strip width=1 alt="Bốn khung với màng là một dải màu nâu. Khung một: ở đỉnh cánh tay của phức hệ I, một ô vuông đặc là NADH để lại hai electron màu đỏ, và bảy chấm dẫn xuống tới màng. Khung hai: ubiquinone nhận hai electron và đi trong màng từ phức hệ I sang phức hệ III. Khung ba: phức hệ III chuyền từng electron một cho cytochrome c ở bên dưới. Khung bốn: cytochrome c đưa electron tới phức hệ IV, nơi oxygen vào từ phía trên và nước rời đi."}
Đường đi của electron. Chấm đỏ lớn là electron đang di chuyển, chấm nhỏ là các nhóm mang chúng ở trong protein. Ở khung cuối, một O₂ cần hai cặp electron từ hai NADH.
:::
:::

Vậy oxygen kết thúc thành nước. Đó là nửa đầu của câu trả lời cho câu hỏi mở đầu chương.

Bước 4 phải diễn ra cẩn thận. Một O₂ dở dang, dư một hay hai electron, là một trong các [[reactive-oxygen-species|dạng oxygen phản ứng]] có thể làm hại tế bào. Phức hệ IV giữ chặt oxygen giữa một nguyên tử sắt và một nguyên tử đồng cho tới khi có đủ bốn electron [@rich2003].

Còn FADH₂ thì sao? Nó không bao giờ rời enzyme của mình, như Chương 3 đã kể. Succinate dehydrogenase chính là phức hệ II, và nó chuyền hai electron qua sắt và lưu huỳnh của riêng nó tới ubiquinone. Vì vậy succinate vào chuỗi ở trạm thứ hai và bỏ qua phức hệ I.

## Chiếc cầu thang vẽ đúng tỉ lệ

@fig:m2-07-ladder cho thấy cũng chuỗi ấy dưới dạng một dốc đi xuống. Đây là cái thang của Chương 3 có thêm các cỗ máy.

::: figure fig:m2-07-ladder {fig=m2-07-ladder width=1 alt="Một cầu thang với thang vôn ở bên trái, từ âm 0,4 ở trên cùng tới dương 0,8 ở dưới cùng. NADH đứng ở âm 0,32, ubiquinone ở dương 0,05, cytochrome c ở dương 0,25, oxygen cùng nước ở dương 0,82. Những mũi tên dài đi xuống qua ba ô màu mận: phức hệ I với bốn proton, phức hệ III với bốn proton và phức hệ IV với hai proton. Một mũi tên ngắn qua phức hệ II nối succinate ở dương 0,03 vào ubiquinone, không có proton nào."}
Chuỗi vẽ thành cầu thang ở pH 7. Mỗi bậc cao bằng hiệu thế của nó [@nelson2021]. Các ô là bốn phức hệ. Các dấu cộng màu xanh là proton, và mục sau nói về chúng.
:::

::: example ex:m2-07-what-a-step-is-worth (Mỗi bậc đáng giá bao nhiêu?)
Tập F2 đã cho cây cầu nối: số electron, nhân điện tích của một mol electron, nhân số vôn. Với hai electron, một vôn đáng giá $2 \times 96.485 \approx 193$ kilôjun trên một mol.

*Phức hệ I,* từ NADH tới ubiquinone: $0.045 + 0.320 = 0.365$ vôn, và $0.365 \times 193 \approx 70.4$ kilôjun trên một mol.

*Phức hệ III,* từ ubiquinone tới cytochrome *c*: $0.254 - 0.045 = 0.209$ vôn, và $0.209 \times 193 \approx 40.3$ kilôjun trên một mol.

*Phức hệ IV,* từ cytochrome *c* tới oxygen: $0.816 - 0.254 = 0.562$ vôn, và $0.562 \times 193 \approx 108.5$ kilôjun trên một mol.

*Gộp lại.* $70.4 + 40.3 + 108.5 = 219.2$ kilôjun trên một mol. Đó là con số 220 của Chương 3, giờ được cắt thành ba khúc.

*Phức hệ II,* từ succinate ở +0,031 vôn tới ubiquinone: $0.045 - 0.031 = 0.014$ vôn, và $0.014 \times 193 \approx 2.7$ kilôjun trên một mol. Ở đây gần như không có độ dốc nào để trả cho công việc.
:::

Đó là các giá trị chuẩn. Trong một ti thể đang làm việc chúng xê dịch, nhưng bức tranh vẫn đúng: ba bậc cao và một bậc bằng. Mỗi bậc cao đáng giá hơn 30,5 kilôjun của một mol ATP ở điều kiện chuẩn. Vì vậy suốt một thời gian dài người ta tìm cái chỗ trong mỗi phức hệ nơi một ATP được làm ra. Ba bậc, ba ATP: nghe thật khớp. Không ai tìm thấy chỗ ấy.
