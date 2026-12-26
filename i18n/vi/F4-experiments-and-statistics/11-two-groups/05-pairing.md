---
title: Ghép cặp
source: content/F4-experiments-and-statistics/11-two-groups/05-pairing.md
source_hash: 1570e20f
translator: agent:f4-ch11
reviewed_by: ""
---

Đôi khi hai nhóm không phải hai đống đơn vị tách rời mà là một tập các cặp được khớp. Bạn trồng hai cây mầm trong mỗi chậu, một cây được điều trị và một cây không. Bạn đo cùng một lá trước khi phun và sau khi phun. Bạn lấy chuột cùng lứa từng hai con một, cho một con thức ăn mới và một con thức ăn cũ. Trong mỗi cặp hai đơn vị giống nhau ở những điều quan trọng, bởi nguồn sinh, bởi nơi chốn hoặc bởi là cùng một đơn vị đo hai lần, nên cặp chia chung những nhiễu loạn làm các đơn vị khác nhau. Phép kiểm định hai nhóm ở các phần trước vứt bỏ sự khớp này, vì nó coi tất cả các đơn vị điều trị là một đống và tất cả các đơn vị đối chứng là một đống khác, độc lập. Khi các đơn vị được khớp cặp, bạn có thể làm tốt hơn.

Ý tưởng là làm việc bên trong mỗi cặp. Với mỗi cặp, lấy hiệu giữa đơn vị điều trị và đơn vị đối chứng được khớp của nó:

$$ d = x_\text{treated} - x_\text{control}. $$

Giờ bạn có một mẫu, các hiệu, mỗi cặp một con số. Nếu phương pháp điều trị chẳng làm gì, các hiệu này tản quanh không; nếu nó thêm một chút, chúng tụ quanh một số dương nhỏ. Vậy câu hỏi hai nhóm thành một câu hỏi một nhóm: trung bình của các hiệu, $\bar{d}$, có đủ xa không để loại trừ may rủi? Bạn trả lời nó bằng một thống kê t có cùng hình hài như trước, tín hiệu $\bar{d}$ trên nhiễu của nó, nơi nhiễu là sai số chuẩn của các hiệu, $s_d / \sqrt{n}$, dựng từ độ trải của các hiệu và số cặp:

$$ t = \frac{\bar{d}}{s_d / \sqrt{n}}. $$

Bậc tự do là $n - 1$, mỗi cặp một bậc trừ cái bị mất cho trung bình của các hiệu.

::: definition def:f4-11-paired-t-test (Phép kiểm định t ghép cặp)
**Phép kiểm định t ghép cặp** được dùng khi hai nhóm được khớp theo từng đơn vị. Nó lấy hiệu bên trong mỗi cặp, thu hai nhóm về một mẫu các hiệu, và kiểm định xem trung bình của các hiệu có đủ xa không để loại trừ tình cờ. Nó là một phép kiểm định t một nhóm trên các hiệu, với bậc tự do kém số cặp một đơn vị.
:::

Vì sao phải nhọc công ghép cặp? Vì nó gỡ bỏ một nhiễu loạn. @fig:f4-11-paired-differences cho thấy điểm mấu chốt trên một nghiên cứu về tăng cân ở tám cặp chuột cùng lứa, nơi một con mỗi cặp được một thức ăn mới. Các lứa khác nhau nhiều: có cặp tăng gần 20 gam, có cặp gần 28, nên các cột thô của cân nặng điều trị và đối chứng trải rộng, từ lứa này sang lứa khác, bởi nhiễu loạn con chuột đến từ lứa nào. Độ trải từ lứa sang lứa đó chẳng dính gì đến thức ăn, nhưng phép kiểm định hai nhóm không tách nó ra khỏi thức ăn được, nên nó chôn hiệu ứng nhỏ của thức ăn trong nhiễu. Ghép cặp triệt tiêu nó. Hiệu bên trong một cặp là giữa hai con cùng lứa, nên nó thoát khỏi cái lứa mà cặp đến từ đó. Cái còn lại trong các hiệu là hiệu ứng của thức ăn và ít gì khác.

::: figure fig:f4-11-paired-differences {fig=f4-11-paired-differences width=0.95 alt="Hai ô về tám cặp chuột cùng lứa. Ô bên trái, mang tiêu đề hai nhóm, có một cột đối chứng và một cột điều trị gồm các điểm tăng cân tính bằng gam, mỗi cột trải rộng từ khoảng 20 đến 29, với một đường mảnh nối mỗi điểm đối chứng với con cùng lứa điều trị của nó. Mỗi đường nối dốc nhẹ lên, nên con chuột điều trị của mỗi cặp tăng hơn con đối chứng một chút, nhưng độ tản mát rộng của các cột giấu điều này đi vì các cột chồng lên nhau gần như hoàn toàn. Ô bên phải, mang tiêu đề các hiệu, cho thấy tám hiệu trong cặp thành một cột điểm, tất cả tụ chặt giữa 0,7 và 1,4 gam, nằm hẳn trên một vạch đánh dấu tại không. Chú thích nêu rằng độ trải rộng của hai cột triệt tiêu trong các hiệu, vốn chặt và nổi rõ trên không."}
Cùng tám cặp, hai cách. Bên trái các cột điều trị và đối chứng trải rộng bởi khác biệt giữa các lứa, và hai cột chồng lên nhau nhiều đến mức hiệu ứng của thức ăn lạc mất, dù mỗi đường nối nghiêng cùng một chiều. Bên phải các hiệu trong cặp được vẽ thành một cột: độ trải từ lứa sang lứa đã triệt tiêu, các hiệu chặt, và chúng nằm hẳn trên không. Ghép cặp đã biến một hiệu ứng bị chôn thành một hiệu ứng rõ.
:::

Các con số làm cái lợi rõ ra. Tám hiệu trong cặp là 1,3, 0,9, 1,2, 0,7, 1,4, 0,8, 1,2 và 0,9 gam. Trung bình của chúng là $\bar{d} = 1.05$ gam và độ lệch chuẩn của chúng là $s_d = 0.26$ gam, nên sai số chuẩn là $0.26 / \sqrt{8} = 0.09$ gam và thống kê t ghép cặp là $1.05 / 0.09 = 11.6$ trên 7 bậc tự do, xa ngoài mọi nghi ngờ hợp lý. Giờ hãy phân tích chính các phép đo ấy như hai nhóm độc lập, bỏ qua việc ghép cặp. Cân nặng điều trị và đối chứng mỗi loại trải khoảng 2,8 gam từ lứa sang lứa, nên sai số chuẩn của khoảng cách phình lên khoảng 1,4 gam, và thống kê t hai nhóm tụt xuống 1,05 trên 1,4, gần 0,75, nói lên chẳng gì cả. Cùng dữ liệu, cùng khoảng cách 1,05 gam, và phép kiểm định dao từ áp đảo sang rỗng tùy theo bạn có dùng việc ghép cặp hay không. Sự khớp chính là toàn bộ cái lợi.

::: check chk:f4-11-when-pair
Bạn có thể nghiên cứu một phương pháp điều trị với mười cặp chuột cùng lứa, hoặc với hai mươi con chuột không họ hàng chia ngẫu nhiên thành hai nhóm mười con. Khi nào thiết kế ghép cặp cho phép kiểm định sắc hơn, và khi nào nó phí công?
:::

Hai điều phải lưu ý khép lại chương. Thứ nhất, việc ghép cặp phải được dựng vào thiết kế trước khi thu thập dữ liệu: bạn khớp các đơn vị, rồi chia mỗi cặp ngẫu nhiên, mỗi con vào một nhóm. Bạn không thể ghép cặp các đơn vị sau khi đã có dữ liệu bằng cách sắp chúng cho trông giống nhau, vì đó là chọn phép so sánh cho hợp câu trả lời. Ghép cặp là việc chia khối của Chương 3 với các khối cỡ hai, và như mọi việc chia khối, nó phải được đặt trước khi bạn thấy kết quả. Thứ hai, ghép cặp chỉ có lợi khi các đơn vị được khớp thật sự giống nhau hơn hai đơn vị rút ngẫu nhiên; nếu các cặp không giống nhau hơn người dưng, bạn tiêu một bậc tự do mà chẳng được gì và phép kiểm định hai nhóm mộc tốt hơn. Hãy ghép cặp khi sự khớp giữ một nhiễu loạn thật, như chuột cùng lứa giữ cái lứa của chúng, và phần thưởng là một phép kiểm định thấy xuyên qua nhiễu mà dạng hai nhóm mù trước nó.
