---
title: Công tắc gồm hai protein ức chế
source: content/F5-mathematical-models-in-biology/07-switches/05-a-switch-of-two-repressors.md
source_hash: "d78a52d1"
translator: agent:f5-ch07
reviewed_by: ""
---

Bạn hiểu một chiếc đồng hồ rõ hơn khi đã tự lắp một chiếc. Năm 2000, Timothy Gardner, Charles Cantor và James Collins dựng một công tắc mà trước đó chưa vi khuẩn nào có [@gardner2000]. Họ không chép lại các gene đường sữa. Họ lấy quy tắc, một vòng dương tính có chỗ cong, rồi làm vật nhỏ nhất tuân theo nó: hai protein ức chế, mỗi protein chặn gene của protein kia. Họ gọi nó là toggle switch, tức công tắc bập bênh, theo tên cái cần gạt lật từ bên này sang bên kia.

Hãy hình dung hai người hàng xóm cùng bật nhạc, và ai cũng vặn nhỏ nhạc của mình khi bên kia to. Cả hai cùng ở một mức vừa phải thì không bền. Một bên to hơn một chút, bên kia vặn nhỏ, bên thứ nhất vặn to lên. Cuối cùng một bên có nhạc và một bên im.

## Đếm dấu trừ

Protein 1, với $x$ bản sao, chặn việc tạo ra protein 2. Protein 2, với $y$ bản sao, chặn việc tạo ra protein 1. Hai dấu trừ, nên vòng là dương tính. Mỗi protein ức chế này cũng làm việc theo cặp hoặc theo nhóm lớn hơn, và điều đó cho chỗ cong.

::: model mod:f5-07-toggle (Hai protein ức chế chặn lẫn nhau) {lean="none: the assumptions are about living cells; the mathematics is in the derivation below"}
*Giả thiết.* Hai protein có các con số như nhau: cùng mức trần $k$, cùng tốc độ mất $g$ và cùng điểm nửa $K_\mathrm{half}$. Mỗi protein chặn theo cặp. Việc đọc gene không được tính thành một bước riêng.

*Phương trình.*
$$ \frac{dx}{dt} = \frac{k}{1 + (y/K_\mathrm{half})^2} - g\,x, \qquad \frac{dy}{dt} = \frac{k}{1 + (x/K_\mathrm{half})^2} - g\,y. $$ {#eq:f5-07-toggle}
Nói bằng lời: *mỗi protein được tạo ra ở tốc độ đầy đủ khi vắng protein kia, ở nửa tốc độ khi protein kia ở điểm nửa của nó, và mất đi như mọi protein khác.*

*Khi nào sai.* Hai protein thật có các con số khác nhau. Gardner và cộng sự để các mức trần và các số mũ khác nhau.
:::

Một phép thử ở hai đầu. Với $y = 0$, phương trình thứ nhất là $dx/dt = k - g\,x$, tức protein của Chương 3 mà không gì chặn. Khi $y$ ở xa trên điểm nửa, gần như không có gì được tạo ra, và $x$ tàn đi.

## Hai con số, một mặt phẳng

Hai protein cần hai trục. Chương 5, Đường pha và mặt phẳng pha, vẽ một hệ như thế thành một [[phase-plane|mặt phẳng pha]]: mỗi điểm là một cặp số, và trạng thái của tế bào đi lại trong mặt phẳng ấy. Đường mà trên đó một trong hai con số đứng yên gọi là [[nullcline|đường nullcline]]. Với $x$, đường này là $x = (k/g)/(1 + (y/K_\mathrm{half})^2)$. Với $k = 125$ mỗi giờ, $g = 0.5$ mỗi giờ và điểm nửa là 100, hãy điền hai hàng cuối.

| Số bản sao $y$ | $1 + (y/100)^2$ | $x$ đứng yên |
| --- | --- | --- |
| 0 | 1 | 250 |
| 50 | 1,25 | 200 |
| 100 | 2 | 125 |
| 200 | 5 | |
| 300 | 10 | |

Đường của $y$ cũng y như vậy, với hai trục đổi chỗ. Ở chỗ hai đường cắt nhau, cả hai con số đứng yên. @fig:f5-07-toggle cho thấy ba giao điểm.

::: figure fig:f5-07-toggle {fig=f5-07-toggle width=0.72 alt="Đồ thị hình vuông, số bản sao của protein 1 theo chiều ngang và của protein 2 theo chiều dọc. Một đường cong đi xuống nét liền và một đường đứt nét cắt nhau ở các vòng tròn tô đầy tại 50 và 200 và tại 200 và 50, và ở một vòng tròn để trống trên đường chéo tại 111 và 111. Đường chéo kẻ chấm. Các đường đi có mũi tên ở dưới nó kết thúc tại 200 và 50, và các đường đi ở trên nó kết thúc tại 50 và 200."}
Mặt phẳng của công tắc bập bênh với số tự đặt. Trên đường nét liền $x$ đứng yên, và trên đường đứt nét $y$ đứng yên. Các mũi tên cho thấy đường đi của tế bào theo thời gian. Đường chéo kẻ chấm là ranh giới giữa hai trạng thái.
:::

::: derivation der:f5-07-toggle (Ba giao điểm) {lean="none: a factorisation of two equations, written out in full"}
*Bước 1. Đo bằng điểm nửa.* Đặt $x = u\,K_\mathrm{half}$ và $y = v\,K_\mathrm{half}$, và dùng lại $q = k/(g\,K_\mathrm{half})$. Khi dừng
$$ u\,(1 + v^2) = q, \qquad v\,(1 + u^2) = q. $$

*Bước 2. Lấy phương trình thứ nhất trừ phương trình thứ hai.* Hai vế trái hơn kém nhau $u + u\,v^2 - v - v\,u^2$. Sắp xếp lại: $(u - v) - u\,v\,(u - v)$. Vậy
$$ (u - v)(1 - u\,v) = 0. $$
Một tích bằng không khi một thừa số của nó bằng không. Điều đó cho hai trường hợp.

*Bước 3. Trường hợp $u\,v = 1$.* Phương trình thứ nhất là $u + (u\,v)\,v = q$, nên $u + v = q$. Với $v = 1/u$ và một lần nhân với $u$, ta được $u^2 - q\,u + 1 = 0$. Đó lại là @eq:f5-07-quadratic. Với $q = 2.5$, cặp số là 2 và 0,5, tức 200 và 50 bản sao.

*Bước 4. Trường hợp $u = v$.* Khi đó $u + u^3 = q$. Vế trái tăng mãi từ không, nên có một nghiệm. Với $q = 2.5$ nghiệm là $u = 1.115$. Cả hai protein có 111 bản sao.
:::

Công tắc hai protein và công tắc một protein tuân theo cùng một điều kiện, $q > 2$. Sự trùng khớp này đến từ số mũ 2 và từ các con số bằng nhau. Lí do thì đúng rộng hơn: hai trạng thái ổn định cần một vòng đủ mạnh ở điểm nửa của nó.

Trạng thái ở giữa không ổn định. Từ (120, 110) tế bào đi tới (200, 50), và từ (110, 120) nó đi tới (50, 200). Do hai phương trình đối xứng, đường chéo là ranh giới: tế bào có nhiều protein 1 hơn thì kết thúc với protein 1.

## Lật công tắc

Muốn lật công tắc, hãy lấy bên đang thắng đi một lúc.

::: example ex:f5-07-flip (Một chuỗi nguyên nhân, từ trạng thái này sang trạng thái kia)
Một tế bào dừng ở 200 bản sao protein 1 và 50 bản sao protein 2. Bây giờ một tín hiệu làm protein 1 không còn ức chế được nữa.

1. Không gì chặn gene của protein 2 nữa. Protein này được tạo ra ở mức đầy đủ 125 bản sao mỗi giờ, và con số của nó tăng.
2. Protein 2 chặn gene của protein 1. Lượng protein 1 tạo ra giảm, và con số của nó giảm.
3. Nếu tín hiệu ngừng sau 1 giờ, các con số là 174 và 129. Protein 1 vẫn dẫn trước. Tế bào quay về trạng thái cũ.
4. Nếu tín hiệu ngừng sau 2 giờ, chúng là 134 và 177. Bây giờ protein 2 dẫn trước. Nó giữ protein 1 ở mức thấp, và tế bào tự đi tiếp tới 50 và 200.

Tín hiệu đã mất, và tế bào ở phía bên kia. (Các con số ở bước 3 và 4 lấy từ một chương trình máy tính ngắn của tác giả.)
:::

::: evidence ev:f5-07-toggle (Một công tắc do người dựng có nhớ không?)
*Câu hỏi.* Hai gene ức chế lẫn nhau có giữ được mỗi trạng thái sau khi tín hiệu đã mất không?

*Phương pháp.* Các tác giả nối hai gene trên một vòng DNA trong *Escherichia coli*. Một ánh sáng xanh lục cho biết bên nào đang bật. Một tín hiệu hoá học được đưa vào trong 6 giờ rồi rửa đi, và ánh sáng được theo dõi [@gardner2000].

*Đối chứng.* Những vi khuẩn khác nhận một vòng DNA thiếu một trong hai protein ức chế, nên không có vòng ảnh hưởng nào khép kín.

*Kết quả.* Với vòng khép kín, vi khuẩn vẫn bật sau khi tín hiệu mất, còn các đối chứng trở về trong vòng 5 giờ. Một loại tín hiệu thứ hai tắt công tắc, và nó vẫn tắt. Ở một phiên bản, cả hai trạng thái được theo dõi 22 giờ không có tín hiệu và không thay đổi.

*Loại trừ.* Một trạng thái kéo dài chỉ vì ánh sáng hoặc tín hiệu tàn chậm. Đối chứng có cùng ánh sáng và cùng tín hiệu.

*Còn bỏ ngỏ.* Trong sáu phiên bản, năm có hai trạng thái và một thì không. Ở phiên bản ấy, hai bên chênh nhau quá nhiều. Vậy bản thiết kế với hai dấu trừ là chưa đủ, và các con số quyết định.
:::

Thất bại cũng dạy ta điều gì đó. Hãy nghĩ về hai đường của @fig:f5-07-toggle. Cho mức trần của protein 2 lớn dần. Đường của nó dời xa đường kia, hai trong ba giao điểm gặp nhau rồi biến mất, và còn lại một trạng thái. Một bài tập để bạn tìm ra điều này bằng bút chì.

::: check chk:f5-07-toggle-table
Hãy điền hai hàng cuối trong bảng của đường nullcline. Trong năm điểm của bảng, điểm nào là trạng thái dừng?
:::

::: check chk:f5-07-toggle-start
Một tế bào của @fig:f5-07-toggle bắt đầu với 20 bản sao protein 1 và 90 bản sao protein 2. Nó kết thúc ở đâu? Một tế bào bắt đầu với đúng 90 bản sao mỗi loại thì kết thúc ở đâu, và bạn có nghĩ sẽ thấy điều này trong một bình không?
:::
