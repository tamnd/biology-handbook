---
title: Một bảng số năm 1913
source: content/M1-proteins-and-enzymes/11-measuring-speed/01-speed-in-a-table-of-1913.md
source_hash: "185639e1"
translator: agent:m1-ch11
reviewed_by: ""
---

Đường mía, tức *sucrose*, là hai đường nhỏ trong một: một glucose nối với một fructose. Trong nước thường, chỗ nối ấy giữ được rất lâu. Nấm men bánh mì, *Saccharomyces cerevisiae*, làm ra một enzyme cắt chỗ nối bằng một phân tử nước. Tên cũ của nó là *invertase*, vì nhát cắt làm đảo ngược một thứ mà bạn nhìn thấy được trong một dụng cụ.

Sucrose trong nước làm mặt phẳng của ánh sáng phân cực quay theo chiều kim đồng hồ. Hỗn hợp glucose và fructose làm nó quay theo chiều kia, vì fructose làm ánh sáng quay mạnh ngược chiều kim đồng hồ. Vậy khi enzyme làm việc, số đọc trên mặt số giảm dần, qua số không rồi sang phía bên kia. Độ giảm đi đều với lượng đường đã bị cắt. Nhà hoá học có thể đọc tình trạng của bình trên một mặt số mà không phải tách riêng chất nào (Tập F3, Chương 5).

Đây là một trong những đường diễn biến theo thời gian của năm 1913. Lúc đầu bình có \qty{20.8}{mmol/L} sucrose ở \qty{25}{°C}, trong một dung dịch đệm có pH 4,7. Hàng thứ hai cho biết số đọc đã giảm bao nhiêu [@michaelis1913].

| Thời gian, phút | 0 | 1 | 6 | 17 | 27 | 38 | 62 | 95 | 1 440 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Độ giảm, tính bằng độ | 0 | 0,025 | 0,177 | 0,394 | 0,537 | 0,727 | 0,877 | 1,023 | 1,178 |

Nếu toàn bộ đường bị cắt, độ giảm sẽ là 1,190 độ. Vậy sau một ngày gần như mọi thứ đã xong. Sau 38 phút, phần đã xong là $0.727/1.190 = 61$ phần trăm.

## Tốc độ nào mới là *tốc độ*?

Hãy nhìn sáu phút đầu: 0,177 độ, tức $0.177/6 = 0.030$ độ mỗi phút. Từ phút 62 đến phút 95, số đọc giảm 0,146 độ trong 33 phút, hay $0.146/33 = 0.0044$ mỗi phút. Đó là một phần bảy của tốc độ đầu. Bạn sẽ in con số nào?

Tốc độ giảm vì nhiều lí do. Đường cạn dần. Hai sản phẩm của nó tích lại. Enzyme có thể từ từ mất nếp gấp. Tất cả trộn vào nhau, và ở đoạn sau bạn không phân biệt được chúng. Lúc đầu thì bạn biết trong bình có gì, vì chính bạn đã cho vào. Vậy hãy lấy [[reaction-rate|tốc độ]] ở lúc đầu, gọi là *tốc độ ban đầu*: độ dốc của đường cong trong những phút đầu, khi các điểm còn nằm trên một đường thẳng (@fig:m1-11-progress).

::: figure fig:m1-11-progress {fig=m1-11-progress width=1 alt="Hai đồ thị của độ giảm số đọc, tính bằng độ, theo thời gian từ 0 đến 120 phút. Trái, 333 milimol đường mỗi lít: các điểm lên tới 4 độ và nằm sát một đường thẳng. Phải, 20,8 milimol mỗi lít: các điểm lên 0,73 độ sau 38 phút rồi cong lại bên dưới một đường đứt nét ở 1,19 độ. Đường thẳng chỉ đi theo những điểm đầu."}
Hai lần chạy năm 1913 với cùng một lượng enzyme. Với nhiều đường (trái), các điểm nằm gần một đường thẳng suốt hai giờ, vì tới lúc đó mới có một phần năm số đường bị cắt. Với ít đường (phải), đường biểu diễn cong lại trong vòng nửa giờ. Các đường thẳng có độ dốc bằng tốc độ ban đầu mà bài báo in. Dữ liệu của Michaelis và Menten [@michaelis1913].
:::

"Lúc đầu" dài bao lâu? Với lần chạy này bài báo cho 0,0211 độ mỗi phút. Nếu bạn kẻ đường thẳng qua sáu phút đầu, bạn được 0,030, còn qua 27 phút đầu bạn được 0,020. Thời gian quá ngắn cho những số đọc quá nhỏ để tin được, còn thời gian quá dài thì đo một cái bình đã mệt. Michaelis và Menten kẻ đường bằng mắt và nói rõ như vậy. Một quy tắc thường dùng ngày nay là dừng khi một phần mười cơ chất đã hết, và đọc vài lần trước lúc đó.

::: example ex:m1-11-degrees-to-moles (Từ độ sang mol)
*Bước 1. Tìm tỉ lệ quy đổi.* Trong bài báo, \qty{0.333}{mol/L} đường cho độ giảm 18,57 độ khi bị cắt hết. Đó là $18.57/0.333 = 55.8$ độ cho một mol trong mỗi lít. Các lần chạy khác cho 54 đến 57, nên hãy lấy 55.

*Bước 2. Chia.* Tốc độ ban đầu 0,0211 độ mỗi phút là $0.0211/55 = 0.000384$ mol mỗi lít trong một phút.

*Bước 3. Đọc nó.* Mỗi phút có khoảng \qty{0.38}{mmol/L} đường bị cắt. Bình bắt đầu với 20,8, nên trong phút đầu chưa tới hai phần trăm số đường mất đi.
:::

## Dừng đồng hồ

Đồng hồ của một thí nghiệm như thế chỉ tốt bằng cách dừng của nó. Hai nhà hoá học cho mỗi mẫu chảy vào soda. Invertase làm việc trong acid yếu và dừng lại trong base. Soda còn thúc nhanh một việc khác. Glucose mới sinh từ sucrose ở một dạng vòng duy nhất, và nó đổi chậm thành hỗn hợp hai dạng có độ quay khác. Những người làm trước đã bỏ sót điều này. Mặt số của họ vẫn còn thay đổi sau khi enzyme đã dừng, và các tốc độ của họ bị sai. Trong soda, sự đổi dạng ấy xong trong vài phút. Michaelis và Menten chờ nửa giờ, đọc, chờ thêm nửa giờ rồi đọc lại. Nếu hai số đọc khớp nhau thì mẫu đã yên.

Còn một thứ thứ hai phải giữ yên. Tốc độ của enzyme phụ thuộc pH (Chương 10, Enzyme tăng tốc phản ứng như thế nào). Một dung dịch đệm giữ pH ấy.

## Vì sao là những phút đầu?

"Sản phẩm tích lại" cho tới đây mới là phỏng đoán. Chúng có ảnh hưởng gì không?

::: evidence ev:m1-11-products-in-the-way (Sản phẩm có làm enzyme chậm lại không?)
*Câu hỏi.* Việc cắt đường chậm dần trong khi chạy. Đó chỉ là vì đường cạn, hay glucose và fructose kìm enzyme lại?

*Phương pháp.* Michaelis và Menten cho glucose hoặc fructose vào bình *ngay từ đầu*, trước khi enzyme kịp làm ra chút nào. Mỗi bình có \qty{83.3}{mmol/L} sucrose và cùng một lượng enzyme. Hai người theo dõi độ giảm của số đọc như trước [@michaelis1913].

*Đối chứng.* Cùng bình ấy với sucrose và không thêm đường nào. Trong một phép thử khác, họ thêm ethanol ở \qty{200}{mmol/L}, để xem một phân tử nhỏ có mặt trong dung dịch đã đủ làm phiền enzyme chưa.

*Kết quả.* Sau 30 phút, số đọc giảm 1,019 độ khi không thêm đường, 0,808 khi thêm glucose, và 0,802 khi thêm fructose. Ethanol hoàn toàn không làm enzyme chậm lại.

*Loại trừ.* Ý cho rằng đường cạn là toàn bộ câu chuyện, vì mọi bình đều bắt đầu với cùng lượng sucrose. Nó cũng loại trừ ý cho rằng chất nào thêm vào cũng gây ra điều ấy.

*Còn bỏ ngỏ.* Phép thử này không cho thấy sản phẩm nằm ở đâu. Chúng có cùng hình dạng với một nửa của cơ chất, và điều đó gợi ý rằng chúng chiếm chỗ của cơ chất. Chương 14, Chặn một enzyme, sẽ bàn tiếp.
:::

Vậy sau nửa giờ, một bình không thêm đường nào cũng là một bình có sản phẩm bên trong. Tốc độ ban đầu là tốc độ khi chưa có chúng.

::: check chk:m1-11-first-rate
Một lần chạy mất 12 phần trăm cơ chất trong 2 phút đầu và 30 phần trăm trong 8 phút đầu. Hãy cho hai tốc độ trung bình, tính bằng phần trăm mỗi phút. Số nào gần tốc độ ban đầu hơn?
:::
