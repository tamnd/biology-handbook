---
title: Thời gian nhân đôi và tốc độ
source: content/F1-biology-by-the-numbers/12-growth/05-doubling-time-and-rate.md
source_hash: 96840b68
translator: agent:f1-ch12
reviewed_by: ""
---

Chương đã đếm tăng trưởng theo lần nhân đôi trọn, điều hợp với một tế bào tách gọn làm đôi. Nhưng tăng trưởng thật ra là trơn, không bước: trong một bình hàng tỉ tế bào, có tế bào đang tách ở mỗi khoảnh khắc, nên con số leo như một đường cong trơn, không phải một cái cầu thang. Để mô tả cú leo trơn đó, và để đo nó, bạn cần tốc độ tăng trưởng, và bạn cần biết nó buộc vào thời gian nhân đôi thế nào.

Dạng trơn của tăng trưởng mũ được viết với cơ số của lôgarit tự nhiên, $e$. Một lượng lớn trơn với cùng một hệ số trong những khoảng thời gian bằng nhau là

$$ N(t) = N_0 \, e^{r t}, $$

nơi $r$ là tốc độ tăng trưởng, với một đơn vị là một trên thời gian, như trên giờ. Tốc độ $r$ nói lượng thêm vào bao nhiêu phần trong một lát thời gian ngắn: một tốc độ $r = \qty{1}{h^{-1}}$ nghĩa là lượng lớn thêm khoảng chính nó mỗi giờ lúc khởi. $r$ càng lớn, cú leo càng nhanh.

Thời gian nhân đôi và tốc độ tăng trưởng là hai cách nói cùng một điều, và một công thức đơn giản nối chúng. Lượng đã nhân đôi khi $N / N_0 = 2$, điều xảy ra ở thời điểm $t_d$ mà tại đó $e^{r t_d} = 2$. Lấy lôgarit tự nhiên của cả hai vế: $r \, t_d = \ln 2$, nên

$$ t_d = \frac{\ln 2}{r}, \qquad r = \frac{\ln 2}{t_d}. $$

Con số $\ln 2 \approx 0.69$ đáng giữ bằng tim, cùng cách bạn giữ $2^{10} \approx 1000$. Nó là cây cầu giữa một thời gian nhân đôi, thứ dễ đo với một cái đồng hồ, và một tốc độ tăng trưởng, thước đo thật thà của tốc độ cho tăng trưởng trơn.

::: estimate est:f1-12-rate (Tốc độ tăng trưởng của *E. coli* là bao nhiêu?)
*E. coli* trong thức ăn dồi dào có thời gian nhân đôi khoảng $t_d = \qty{20}{min} = \qty{0.33}{h}$. Tốc độ tăng trưởng của nó là

$$ r = \frac{\ln 2}{t_d} = \frac{0.69}{\qty{0.33}{h}} \approx \qty{2.1}{h^{-1}}. $$

Vậy ở tốc độ tối đa một mẻ nuôi *E. coli* lớn thêm khoảng gấp đôi chính nó mỗi giờ, điều khớp với ba lần nhân đôi một giờ tìm được bằng đếm: ba lần nhân đôi nhân với $2^3 = 8$ mỗi giờ, và $e^{2.1} \approx 8$ cũng vậy.
:::

Một thời gian nhân đôi là một trong những con số dễ đo nhất, và bạn có thể đo một cái ở nhà. Bất cứ thứ gì đang lớn mà bạn có thể đếm hay cân mỗi ngày đều được: một cây nổi trên mặt nước, một lọ men, một mẻ nuôi của bất cứ cái gì nhân lên. Đếm nó ngày qua ngày, vẽ số đếm trên một trục lôgarit, và đọc thời gian nhân đôi ra từ phần thẳng của cú leo.

::: lab lab:f1-12-doubling-time (Đo một thời gian nhân đôi) {kind=home kit=kitchen hazard=0 minutes=15 replicates=2 control="chạy một lọ thứ hai ở cùng chỗ và kiểm rằng hai thời gian nhân đôi khớp nhau trong khoảng một phần năm" people=none}
*Câu hỏi.* Một dân số đang lớn mất bao lâu để nhân đôi, và thời gian nhân đôi đều đến đâu khi thức ăn và chỗ còn dồi dào?

*Dự đoán của bạn.* Trước khi bắt đầu, hãy đoán thời gian nhân đôi của dân số bạn chọn tính bằng ngày, và đoán bao nhiêu ngày cho đến khi nó lấp đầy bình chứa của nó. Viết cả hai ra.

::: safety
Bài này có ít mối nguy vật lý. Hãy để cái lọ xa tầm với của trẻ nhỏ, rửa tay sau khi bạn chạm nước ao hay men, và đổ nước đã dùng xuống cống, không phải vào một ao hay suối, để bạn không đưa một cây hay một vi sinh vật giữa các vùng nước.
:::

*Bạn cần.* Một cái lọ hay bát trong, nước, và một dân số sống nhỏ mà bạn có thể đếm hay theo dõi mỗi ngày. Bèo tấm, loài cây nổi bé của ao, chạy tốt: khởi với vài lá bèo trong một bát nước trên một bệ cửa sổ sáng và đếm số lá bèo mỗi ngày. Một gói men nở trong nước đường, với độ sâu của bọt đánh dấu mỗi giờ, chạy nhanh hơn.

*Các bước.*

1. Khởi với một lượng nhỏ, đã đếm: vài lá bèo, hay một mức bọt men đã đánh dấu.
2. Mỗi ngày, hay mỗi giờ với men, đếm số lá bèo hay đánh dấu mức. Viết con số và thời điểm.
3. Giữ thức ăn và chỗ dồi dào: đừng nhồi chật cái lọ, và châm thêm nước hay đường khi cần.
4. Vẽ số đếm theo thời gian trên một trục lôgarit. Đọc thời gian nhân đôi ra từ phần thẳng: thời gian để số đếm đi từ một giá trị bất kì lên gấp đôi giá trị đó.

*Phân tích.* Trên một trục lôgarit cú lên lúc đầu là một đường thẳng, và thời gian nhân đôi là thời gian để leo lên một lần nhân đôi. Bèo tấm trên một bệ sáng nhân đôi trong khoảng hai tới bốn ngày; men trong nước đường ấm trong khoảng hai giờ. Hai lọ của bạn cho một khoảng thật thà.

*Cái gì có thể sai.* Nếu bạn nhồi chật cái lọ ngay lúc khởi, dân số đã gần trần của nó và không bao giờ cho thấy nhân đôi tự do; hãy khởi thưa. Nếu ánh sáng hay hơi ấm thấp, tăng trưởng chậm và thời gian nhân đôi dài nhưng vẫn thật. Một số đếm thôi leo là đã chạm sức chứa của @sec:why-it-never-happens, nên hãy đọc thời gian nhân đôi chỉ từ phần đầu, thẳng.

*Tiếp theo.* Hãy ngắm đường cong bẻ. Sau mấy ngày bèo tấm phủ kín mặt nước và số đếm bằng phẳng lại: bạn đã vẽ đường cong logistic của @sec:why-it-never-happens bằng chính cái cây của mình. Đánh dấu ngày cú bẻ bắt đầu và số đếm cuối, sức chứa của cái lọ của bạn.
:::

Các thời gian nhân đôi của những thứ sống trải trên một khoảng rộng, và @fig:f1-12-doubling-times đặt vài cái cạnh nhau trên một trục lôgarit. *E. coli* trong thức ăn dồi dào ngồi ở đầu nhanh, khoảng 20 phút. Men nở mất khoảng 90 phút. Một tế bào người nuôi trong đĩa mất khoảng một ngày. Bèo tấm trên một bệ cửa mất mấy ngày. Và số người trên Trái Đất, qua thế kỉ hai mươi, nhân đôi chỉ khoảng mỗi 40 năm. Khoảng từ một con vi khuẩn tới một dân số người là khoảng một triệu lần về thời gian nhân đôi, thế mà mỗi cái trong chúng là tăng trưởng mũ với cùng số học, đọc ở một nhịp khác nhau.

::: figure fig:f1-12-doubling-times {fig=f1-12-doubling-times width=0.85 alt="Một biểu đồ với một trục lôgarit của thời gian nhân đôi, chạy từ khoảng mười phút tới khoảng một trăm năm, đánh dấu ở một giờ, một ngày, một năm. Năm thanh, mỗi thanh một dân số sống. E. coli trong thức ăn dồi dào ngắn nhất ở khoảng hai mươi phút. Men nở ở khoảng chín mươi phút. Một tế bào người trong đĩa ở khoảng một ngày. Bèo tấm trên một bệ cửa sổ ở khoảng ba ngày. Dân số người của thế kỉ hai mươi dài nhất ở khoảng bốn mươi năm. Các thanh trải hơn một triệu lần về thời gian, cho thấy cùng số học nhân đôi chạy ở những nhịp từ phút tới thập kỉ."}
Các thời gian nhân đôi trên một trục lôgarit, từ một con vi khuẩn tới dân số người. Khoảng này hơn một triệu lần, từ 20 phút cho *E. coli* trong thức ăn dồi dào tới khoảng 40 năm cho số người trong thế kỉ trước. Số học của nhân đôi là như nhau ở mọi nhịp; chỉ cái đồng hồ thay đổi. Tốc độ của vi khuẩn và tế bào lấy từ [@milo2015]; cách đọc một tốc độ từ một đường cong tăng trưởng lấy từ [@monod1949].
:::

::: check chk:f1-12-td-and-r
Hãy viết công thức nối thời gian nhân đôi $t_d$ và tốc độ tăng trưởng $r$. Dùng nó để tìm tốc độ tăng trưởng của một mẻ nuôi tế bào người với thời gian nhân đôi một ngày, theo đơn vị trên ngày.
:::

::: check chk:f1-12-measure
Hãy phác cách bạn sẽ đo một thời gian nhân đôi từ các số đếm hằng ngày của một dân số đang lớn. Vì sao bạn đọc thời gian nhân đôi ra từ phần thẳng của đường cong trên một trục lôgarit, chứ không từ phần sau, bằng phẳng hơn?
:::
