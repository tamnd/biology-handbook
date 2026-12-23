---
title: Kiểm từ một hướng thứ hai
source: content/F1-biology-by-the-numbers/03-the-envelope/06-check-from-a-second-direction.md
source_hash: 189a0faa
translator: agent:f1-ch03
reviewed_by: ""
---

Một ước lượng từ một chuỗi phỏng đoán duy nhất có thể sai nếu một thừa số lệch nặng, và không gì bên trong chuỗi sẽ cảnh báo bạn. Sự phòng vệ chống lại điều này là ước lượng cùng đại lượng theo một cách thứ hai, qua một phép tách khác, và xem hai đáp số có khớp nhau không. Nếu có, cả hai có lẽ đều vững, vì khó có chuyện hai bộ phỏng đoán không liên quan lại sai đúng theo cách cần thiết để gặp nhau tại cùng một con số sai. Sự khớp nhau từ một hướng thứ hai là phép kiểm mạnh nhất mà một ước lượng có thể có, và nó chỉ tốn thêm một chút công.

Hãy ước lượng số lá trên cây một lần nữa, lần này không phải bằng cách đếm lên qua sự phân nhánh mà bằng diện tích. Tán bắt ánh nắng bằng những chiếc lá của nó, và người làm rừng biết rằng một cái cây mang vài mét vuông lá cho mỗi mét vuông mặt đất nó che bóng, vì những chiếc lá chồng lên nhau thành các lớp. Vậy tổng diện tích lá là vài lần diện tích mặt đất của tán, và chia cho diện tích của một chiếc lá cho số lá. Không một thừa số nào của phép tách này được chung với số đếm theo từng nhánh, nên nó là một hướng thứ hai thật.

::: estimate est:f1-03-leaf-area (Số lá trên một cây, theo diện tích)
Lấy một tán rộng khoảng mười mét, nên bán kính khoảng năm mét, che một mảng mặt đất diện tích
$$ A = 4 \times \pi \times (\qty{5}{m})^2 \approx \qty{3e2}{m^2}, $$
trong đó hệ số 4 là vài lớp lá xếp chồng trên mỗi mảng mặt đất, một đại lượng người làm rừng gọi là chỉ số diện tích lá. Một chiếc lá rộng che khoảng năm mươi xentimét vuông,
$$ A_\mathrm{leaf} = \qty{50}{cm^2} = \qty{5e-3}{m^2}, $$
nên số lá là tổng diện tích lá chia cho diện tích của một chiếc:
$$ N = \frac{A}{A_\mathrm{leaf}} = \frac{\qty{3e2}{m^2}}{\qty{5e-3}{m^2}} = 6 \times 10^{4}. $$
Khoảng sáu mươi nghìn lá, theo một lối không chung gì với số đếm theo nhánh.
:::

Hai ước lượng khớp nhau. Số đếm theo nhánh cho khoảng $1 \times 10^{5}$ lá, và số đếm theo diện tích cho khoảng $6 \times 10^{4}$. Hai cái này khác nhau một hệ số nhỏ hơn hai, nằm gọn trong khoảng trung thực của mỗi cái, và chúng được đạt tới qua những phỏng đoán hoàn toàn riêng rẽ. @fig:f1-03-two-directions vẽ hai lối gặp nhau tại cùng một chỗ trên thang. Khi hai ước lượng trung thực của một đại lượng rơi vào trong vòng một hệ số vài lần của nhau, bạn có thể tin bậc độ lớn một cách vững vàng, vững hơn nhiều so với mức mà một ước lượng tự nó bảo đảm.

::: figure fig:f1-03-two-directions {fig=f1-03-two-directions width=0.85 alt="Một dải dọc ở giữa trên một thang lôgarit của số lá, quanh 100000. Từ bên trái, một mũi tên ghi là theo số nhánh, 1 nhân mười mũ năm, chỉ vào dải. Từ bên phải, một mũi tên ghi là theo diện tích lá, 6 nhân mười mũ bốn, chỉ vào cùng dải. Hai mũi tên gặp nhau bên trong dải, cho thấy hai ước lượng độc lập khớp nhau tới trong vòng một hệ số hai."}
Hai lối tới một đáp số. Số đếm từng nhánh một đến từ một phía tại khoảng $10^{5}$; số đếm theo diện tích lá đến từ phía kia tại khoảng $6 \times 10^{4}$. Chúng gặp nhau trong vòng một hệ số hai. Sự khớp nhau từ hai hướng độc lập là dấu hiệu chắc chắn nhất rằng một ước lượng là vững.
:::

Đây là cách các ước lượng kiếm được lòng tin khi không số đếm nào khả dĩ, tức là hầu hết thời gian trong sinh học. Bạn đã thấy ý tưởng này rồi ở Chương 2, nơi một ước lượng thô số tế bào của cơ thể từ khối lượng của nó khớp với số đếm cẩn thận theo từng mô, và sự khớp đó là cái cho phép ta tin bậc độ lớn. Thói quen là như nhau: đạt tới con số hai lần, theo những lối không chung phỏng đoán, và tin nó chỉ đến mức hai lối khớp nhau. Nơi chúng lệch nhau hơn một hệ số mười, một trong các phép tách giấu một thừa số tồi, và chính sự lệch nhau là cái phát hiện hữu ích, chỉ ra bước cần xem xét.

::: check chk:f1-03-second-route
Hãy cho một cách thứ hai, độc lập, để ước lượng số hạt gạo trong lọ của @lab:f1-03-grains-in-a-jar, không chung thừa số nào với "số hạt mỗi thìa nhân số thìa mỗi lọ". Nêu các thừa số của lối thứ hai của bạn.
:::

::: check chk:f1-03-agree
Hai học sinh ước lượng số kiến trên một cánh đồng. Một người được $2 \times 10^{6}$, người kia được $5 \times 10^{8}$. Hai cái này có khớp nhau theo nghĩa của mục này không? Hãy nói khoảng cách đó bảo họ làm gì tiếp theo.
:::
