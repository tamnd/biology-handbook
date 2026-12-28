---
title: Ưu thế thể dị hợp
source: content/E1-evolution/06-how-selection-moves-a-trait/03-heterozygote-advantage.md
source_hash: a770392b
translator: agent:e1-ch06
reviewed_by: ""
---

Trong thập niên 1950, Terumi Mukai và Allan Burdick nuôi ruồi giấm *Drosophila melanogaster* mang một allele rất giống allele ở mọt của Dawson. Con ruồi có hai bản sao của nó chết trước khi trưởng thành. Theo quy luật ở mục trước, tỉ lệ của nó phải nhích dần xuống 0. Nhưng không phải vậy. Tỉ lệ giảm trong vài thế hệ rồi dừng ở khoảng một bản sao trong năm [@mukai1959]. Một allele gây chết vẫn phổ biến. Làm sao có thể như thế?

::: evidence ev:e1-06-flies (Vì sao một allele gây chết vẫn phổ biến?)
*Câu hỏi.* Allele gây chết có đi về 0 như một allele lặn thông thường không, hay có gì đó giữ nó lại?

*Phương pháp.* Mukai và Burdick lập hai quần thể với allele bình thường ở tỉ lệ 0,5 và nuôi mỗi quần thể qua 15 thế hệ. Allele bình thường tăng lên, nhưng chỉ đến khoảng 0,79. Với một allele lặn gây chết thông thường, đến lúc đó nó phải ở gần 0,94. Vì vậy họ lập thêm hai quần thể từ phía bên kia, với allele bình thường ở 0,975 [@mukai1959; @herron2014tutorial].

*Đối chứng.* Điểm xuất phát thứ hai là đối chứng cho thời gian. Nếu các quần thể đầu chỉ đi chậm trên đường về 1, thì một quần thể bắt đầu cao hơn 0,79 phải đi tiếp lên.

*Kết quả.* Allele bình thường đi *xuống*, từ 0,975 về khoảng 0,79. Hai điểm xuất phát gặp nhau ở cùng một tỉ lệ.

*Loại trừ.* Nó loại trừ một allele có hại chỉ đang rời đi chậm, vì khi đó không quần thể nào mất bớt allele bình thường. Một tỉ lệ mà cả hai phía cùng đi tới thì được một thứ gì đó giữ ở đấy.

*Còn bỏ ngỏ.* Cách đọc tốt nhất là ruồi có một bản sao sống tốt hơn ruồi bình thường. Nhưng một allele tốt của một gene *bên cạnh*, được truyền cùng với allele gây chết, có thể cho cùng kết quả. Các tác giả kiểm tra điều này ở bốn quần thể nữa với những nền di truyền khác. Ở đó thể dị hợp cũng trở nên phổ biến, rồi về sau giảm đi phần nào [@mukai1961].
:::

::: definition def:e1-06-heterozygote-advantage (Ưu thế thể dị hợp) {lean="none: a name for an order of three fitness values, not a statement"}
Có **ưu thế thể dị hợp** ở một gene khi các cá thể có hai allele khác nhau có giá trị thích nghi cao hơn các cá thể có cặp allele giống nhau, dù là cặp nào. Viết bằng chữ: $w_{12}$ lớn hơn $w_{11}$ và lớn hơn $w_{22}$.
:::

## Nơi hai lực đẩy triệt tiêu nhau

Hãy nhìn lại dấu ngoặc của @prop:e1-06-allele-change: $p(w_{11} - w_{12}) + q(w_{12} - w_{22})$. Khi có ưu thế thể dị hợp, hiệu thứ nhất âm và hiệu thứ hai dương. Khi $A$ phổ biến, phần thứ nhất thắng và $A$ giảm. Khi $A$ hiếm, phần thứ hai thắng và $A$ tăng. Ở giữa có một tỉ lệ mà tại đó hai phần triệt tiêu nhau và không có gì dịch chuyển.

::: principle prin:e1-06-balance (Chọn lọc có thể giữ lại hai allele) {scope="một gene có hai allele, giao phối ngẫu nhiên, giá trị thích nghi không đổi, một quần thể lớn" evidence=ev:e1-06-flies}
Khi có ưu thế thể dị hợp, chọn lọc đưa tỉ lệ của $A$ từ bất kì điểm xuất phát nào nằm giữa 0 và 1 về điểm cân bằng
$$ p_\mathrm{e} = \frac{w_{12} - w_{22}}{(w_{12} - w_{11}) + (w_{12} - w_{22})}, $$
và giữ nó ở đó. Chữ e nhỏ là viết tắt của "equilibrium", tiếng Anh nghĩa là cân bằng, một trạng thái không thay đổi.
:::

Hãy đọc công thức bằng lời. Mỗi cặp allele giống nhau trả một cái giá: phần mà giá trị thích nghi của nó thấp hơn thể dị hợp. Tỉ lệ của $A$ ở điểm cân bằng là cái giá của $aa$ chia cho tổng hai cái giá. Làm $aa$ càng đắt thì $A$ càng nhiều.

Bạn có thể dùng công thức theo chiều ngược lại. Ở ruồi, $w_{12} = 1$ và $w_{22} = 0$, nên cái giá của cặp gây chết là 1. Điểm cân bằng ở 0,79 khi đó cần cái giá 0,27 cho cặp bình thường, vì $1/(1 + 0.27) = 0.79$. Vậy ruồi bình thường có giá trị thích nghi bằng khoảng 0,73 của thể dị hợp. Con số này là phép tính của chúng tôi từ điểm cân bằng, không phải một số đếm ruồi. Các đường cong của @fig:e1-06-balance dùng nó.

::: figure fig:e1-06-balance {fig=e1-06-balance width=0.95 alt="Một đồ thị của tỉ lệ allele bình thường theo thế hệ từ 0 đến 30. Một đường cong bắt đầu ở 0,5 và đi lên. Một đường khác bắt đầu ở 0,975 và đi xuống. Cả hai uốn về một đường ngang đứt ở 0,79. Một đường cong thứ ba, mảnh và đứt, bắt đầu ở 0,5 và đi tiếp lên về phía 1; đó là quy luật cho một allele lặn gây chết thông thường."}
Hai điểm xuất phát, một điểm cân bằng. Các đường cong liền được tính với các giá trị thích nghi 0,73, 1 và 0, đặt điểm cân bằng ở 0,79, tỉ lệ mà các quần thể của Mukai và Burdick đi tới. Đường cong mảnh, đứt cho thấy điều mà một allele lặn gây chết thông thường sẽ làm.
:::

## Allele hồng cầu hình liềm ở nơi có nhiều sốt rét

Trường hợp được nghiên cứu kĩ nhất nằm ở người. Haemoglobin là protein chở oxygen trong hồng cầu. Một allele của gene này, gọi là S, làm đổi một amino acid; allele phổ biến gọi là A. Một em bé có hai bản sao S mắc bệnh hồng cầu hình liềm, một bệnh nặng. Một em bé có một bản sao thì khoẻ mạnh trong hầu hết điều kiện. Năm 1954, Anthony Allison báo cáo rằng trẻ có một bản sao ít bị sốt rét hơn [@allison1954]. Một nghiên cứu về sau ở miền tây Kenya theo dõi trẻ nhỏ và thấy ít ca tử vong hơn ở các em có một bản sao S, nhất là trong khoảng từ 2 đến 16 tháng tuổi [@aidoo2002].

Vậy ở nơi có nhiều sốt rét, có hai cái giá. Trẻ có hai bản sao A chết vì sốt rét nhiều hơn, và trẻ có hai bản sao S phải chịu bệnh hồng cầu hình liềm.

::: example ex:e1-06-sickle-balance (Điểm cân bằng của allele hồng cầu hình liềm)
Với những nơi có nhiều sốt rét, Philip Hedrick ước lượng giá trị thích nghi tương đối là $w_{11} = 0.86$ cho AA, $w_{12} = 0.98$ cho AS và $w_{22} = 0.11$ cho SS [@hedrick2012]. (Chuẩn có giá trị 1 của ông là một allele thứ ba, C.) Tỉ lệ của S ở điểm cân bằng là cái giá của AA chia cho tổng hai cái giá:
$$ q_\mathrm{e} = \frac{w_{12} - w_{11}}{(w_{12} - w_{11}) + (w_{12} - w_{22})} = 0.12. $$
Vậy khoảng một trong tám bản sao là S, đúng với giá trị mà Hedrick đưa ra. Ở tỉ lệ này, trong mỗi trăm em bé mới sinh có khoảng 21 em có một bản sao S, và có từ 1 đến 2 em có hai bản.
:::

Hãy nhìn cả hai mặt của kết quả đó. Nhiều em được bảo vệ, và ở mỗi thế hệ có một số em sinh ra với một bệnh nặng. Chọn lọc không tìm ra trạng thái tốt nhất cho quần thể. Nó dừng ở nơi hai cái giá triệt tiêu nhau.

Điểm cân bằng cũng phụ thuộc vào nơi chốn. Khi không có sốt rét, cái giá của AA biến mất, và S trở thành một allele lặn có hại thông thường, giảm chậm như ở @sec:many-generations. "Allele tốt" và "allele xấu" không phải là tính chất của DNA. Chúng là kết quả của DNA ở một nơi nhất định.

Mục này giải thích vì sao một allele có thể vẫn phổ biến. Nó không phải là lời khuyên y tế. Ai có câu hỏi về bệnh hồng cầu hình liềm hay bệnh sốt rét nên hỏi bác sĩ hoặc y tá.

::: check chk:e1-06-equal-prices
Hai allele có ưu thế thể dị hợp, với $w_{11} = 0.9$, $w_{12} = 1$ và $w_{22} = 0.9$. Điểm cân bằng ở đâu? Nó ở đâu khi $w_{22}$ giảm xuống 0,7?
:::

::: check chk:e1-06-no-malaria
Một nước chấm dứt được bệnh sốt rét. Tỉ lệ của S thay đổi thế nào trong các thế hệ sau, và vì sao nó không sớm về 0?
:::
