---
title: Quả tim trên cầu thang
source: content/A2-human-anatomy-and-physiology/10-heart-and-vessels/07-the-heart-on-the-stairs.md
source_hash: "ac55c1ab"
translator: agent:a2-ch10
reviewed_by: ""
---

Bạn lỡ chuyến thang máy và chạy lên bốn tầng lầu. Lên đến nơi, tim bạn đập thình thịch. Bạn đã đo mạch ở Tập F12, và mạch cho biết tim đập *bao nhiêu lần*. Nhưng lúc này nó chuyển đi bao nhiêu máu? Không ai cầm một cái bình hứng dưới động mạch chủ được. Năm 1870 nhà sinh lí học người Đức Adolf Fick có một ý tưởng không cần đến bình [@roguin2020].

## Đếm oxygen để biết lượng máu

::: derivation der:a2-10-fick (Ý tưởng của Fick) {lean="none: an application of conservation of oxygen to the flow of blood"}
1. Trong một phút, phổi trao cho máu một thể tích oxygen nào đó. Ở trạng thái dừng, đó là lượng cơ thể dùng, $\dot V_{\mathrm{O}_2}$. Có thể đo nó ở miệng.
2. Mỗi lít máu đến phổi với hàm lượng oxygen $C_\mathrm{v}$ và ra đi với hàm lượng $C_\mathrm{a}$. Vậy mỗi lít nhận thêm $C_\mathrm{a} - C_\mathrm{v}$.
3. Trong một phút có $\dot Q$ lít đi qua phổi. Tất cả cùng nhau nhận $\dot Q \, (C_\mathrm{a} - C_\mathrm{v})$.
4. Không có oxygen nào mất đi, nên hai lượng bằng nhau:
$$ \dot V_{\mathrm{O}_2} = \dot Q \, (C_\mathrm{a} - C_\mathrm{v}), \qquad \dot Q = \frac{\dot V_{\mathrm{O}_2}}{C_\mathrm{a} - C_\mathrm{v}}. $$
:::

Đó là mẹo của một nhân viên phải tìm xem có bao nhiêu xe buýt đã đến. Nếu mỗi xe chở 50 người và 250 người đã rời bến, thì đã có 5 xe.

::: example ex:a2-10-fick-at-rest (Một người lúc nghỉ)
Lúc nghỉ cơ thể dùng \qty{250}{mL} oxygen trong một phút. Máu trên đường đi mang \qty{200}{mL} trong mỗi lít, và máu trộn trên đường về mang \qty{150}{mL} (Chương 9, Máu). Mỗi lít đã để lại \qty{50}{mL}. Vậy
$$ \dot Q = \frac{\qty{250}{mL/min}}{\qty{50}{mL/L}} = \qty{5}{L/min}. $$
Phép tính với oxygen cho đúng kết quả ta đã có từ mạch và thể tích tâm thu ở @sec:harveys-count-of-the-blood. Hai cách không có chung một phép đo nào mà khớp nhau.
:::

Chữ *trộn* có ý nghĩa quan trọng. Máu từ cơ tim làm việc nặng trở về gần như cạn oxygen, còn máu từ da trở về gần như còn đầy. Chỉ ở nửa phải của tim chúng mới được khuấy lẫn vào nhau. Vì vậy mẫu máu phải lấy từ đó, qua một ống mảnh và dài luồn trong tĩnh mạch. Đây là việc của bệnh viện.

::: simulation sim:a2-10-flowfick (Tính lượng máu tim bơm từ oxygen) {sim=flowfick}
Chương trình `flowfick` tìm xem tim bơm bao nhiêu máu trong một phút, theo một ý tưởng mà Adolf Fick công bố năm 1870 [@laszlo2004]. Các con số là số tròn cho một người lớn lúc nghỉ. Cơ thể lấy vào 250 mL oxygen mỗi phút. Một lít máu chứa 200 mL oxygen trong động mạch và 150 mL trong máu tĩnh mạch đã trộn, nên mỗi lít để lại 50 mL. Lượng máu tim bơm, còn gọi là cung lượng tim, là 250 chia cho 50, tức 5 lít mỗi phút, hay 71 mL cho mỗi nhịp trong 70 nhịp. Sau đó chương trình làm ba phép đo 10 000 lần, mỗi phép đo có sai số ngẫu nhiên 2 phần trăm, và ghi các đáp số vào `sims/A2/flowfick/out/`. Trong 100 đáp số, có 95 nằm giữa 4,17 và 6,19 lít mỗi phút. Sai số 2 phần trăm ở hai số lớn trở thành 10 phần trăm của hiệu nhỏ giữa chúng. Số mầm của các số ngẫu nhiên là 20270101. Đây là một mô hình để dạy học với các con số tròn. Nó không phải là dụng cụ y tế, và nó không đưa ra lời khuyên nào về tim của một người.

*Điều nó bỏ qua.* Lượng oxygen được dùng và dòng máu đều ổn định, còn một người thật phải giữ nguyên một trạng thái trong suốt phép đo. Máu tĩnh mạch phải là máu đã trộn, lấy ở gần tim, vì mỗi cơ quan lấy đi phần oxygen của riêng nó. Các sai số ở đây là ngẫu nhiên. Một dụng cụ luôn cho số đọc quá cao gây ra sai số mà không lần đo lặp lại nào xoá được.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./A2/flowfick -uptake 2000 -venous 75 -rate 150`, một người đang gắng sức. Lượng máu tim bơm là 16 lít mỗi phút, và mỗi nhịp đẩy đi 107 mL. Sau đó hãy chạy với `-error 1`. Trước khi xem kết quả, hãy nói khoảng cách giữa hai đầu sẽ thay đổi thế nào.
:::

## Ba thừa số

Lượng oxygen dùng là tích của ba con số: nhịp tim, thể tích tâm thu, và phần mỗi lít để lại. Khi nó tăng, số nào trong ba số tăng?

::: evidence ev:a2-10-upright-bicycle (Từ lúc nghỉ đến gắng sức tối đa, cái gì tăng?)
*Câu hỏi.* Nhịp tim, thể tích tâm thu và lượng oxygen để lại tăng bao nhiêu?

*Phương pháp.* Michael Higginbotham và cộng sự cho 24 người đàn ông đạp xe tại chỗ, ngồi thẳng, từ lúc nghỉ đến mức nặng nhất mà họ còn giữ được. Họ đo oxygen ở miệng, oxygen trong máu trước và sau phổi, và nhịp tim [@higginbotham1986].

*Đối chứng.* Mỗi người được so với chính mình lúc nghỉ, trong cùng tư thế. Để so những người có kích thước khác nhau, các thể tích được tính trên mỗi mét vuông bề mặt cơ thể.

*Kết quả.* Lượng oxygen dùng tăng từ 0,33 lên \qty{2.55}{L/min}. Nhịp tim đi từ 73 lên 167 nhịp mỗi phút, thể tích tâm thu từ 41 lên \qty{58}{mL} trên mỗi mét vuông, và lượng oxygen để lại từ 58 lên \qty{141}{mL} trong mỗi lít.

*Loại trừ.* Ý cho rằng tim đáp ứng chỉ bằng nhịp. Thể tích tâm thu cũng tăng, và các mô lấy cạn mỗi lít hơn.

*Còn bỏ ngỏ.* Tất cả đều là đàn ông. Thể tích tâm thu thay đổi ra sao ở gần mức cao nhất thì khác nhau giữa các nghiên cứu và giữa người với người.
:::

::: example ex:a2-10-three-factors (Thừa số nào góp nhiều nhất?)
Chia mỗi số lúc gắng sức tối đa cho số lúc nghỉ:
$$ 167/73 = 2.29, \qquad 58/41 = 1.41, \qquad 141/58 = 2.43. $$
Tích của chúng là $2.29 \times 1.41 \times 2.43 = 7.85$, còn chính lượng oxygen dùng tăng $2.55/0.33 = 7.7$ lần. Khác biệt nhỏ ấy đến từ việc lấy trung bình và làm tròn. Nhịp tim và lượng oxygen để lại làm phần lớn công việc, và thể tích tâm thu góp thêm.
:::

@fig:a2-10-stairs vẽ cung lượng thành một diện tích: nhịp tim theo chiều ngang và thể tích tâm thu theo chiều dọc. Từ lúc nghỉ đến gắng sức tối đa, diện tích tăng từ 3,0 lên \qty{9.7}{L/min} trên mỗi mét vuông, hơn ba lần.

::: figure fig:a2-10-stairs {fig=a2-10-stairs width=1 alt="Hình a: hai hình chữ nhật chung một góc. Chiều ngang là nhịp tim tính bằng nhịp mỗi phút, chiều dọc là thể tích tâm thu tính bằng mililít trên mỗi mét vuông bề mặt cơ thể. Hình chữ nhật nhỏ ứng với lúc nghỉ rộng 73 và cao 41, với diện tích 3,0 lít mỗi phút. Hình lớn ứng với gắng sức tối đa rộng 167 và cao 58, với diện tích 9,7. Hình b: hai cột cho một lít máu động mạch. Lúc nghỉ có 58 mililít oxygen được để lại, và lúc gắng sức tối đa là 141."}
Hai mươi bốn người đàn ông đạp xe tại chỗ, lúc nghỉ và lúc gắng sức tối đa [@higginbotham1986]. (a) Cung lượng là một diện tích, nhịp nhân thể tích tâm thu, trên mỗi mét vuông bề mặt cơ thể. (b) Lượng oxygen mà mỗi lít máu để lại trong cơ thể.
:::

Thể tích tâm thu lớn hơn từ đâu ra? Tim không thể gửi đi thứ không trở về. Ở mỗi bước chân, các cơ của chân bóp các tĩnh mạch của chúng và đẩy máu lên. Tiểu động mạch của các cơ đang làm việc mở ra, nên sức cản giảm. Nhiều máu hơn về tâm nhĩ phải, tâm thất bị kéo giãn nhiều hơn, và chúng ném mạnh hơn. Và các dây thần kinh buông sợi cương thứ nhất rồi kéo sợi thứ hai. Cái bơm, các vòi khoá và các tĩnh mạch cùng thay đổi.

## Một quả tim tập luyện

Điều gì xảy ra sau vài tuần tập? Robert Spina và cộng sự cho sáu phụ nữ và sáu người đàn ông khoảng 25 tuổi tập trong 12 tuần. Cung lượng lớn nhất tăng từ 18,1 lên \qty{20.2}{L/min}. Thể tích tâm thu lớn nhất tăng từ 97 lên \qty{113}{mL}, còn nhịp tim cao nhất giảm một chút, từ 185 xuống 180 nhịp mỗi phút [@spina1992]. Vậy toàn bộ phần tăng đến từ thể tích tâm thu. Mười hai người là một nhóm nhỏ.

Đó cũng là thay đổi làm cho mạch chậm lúc nghỉ ở @ex:a2-10-slow-pulse. Trước khi bắt đầu tập nặng sau một lần ốm, hoặc nếu có lúc nào bạn thấy đau ngực khi leo cầu thang, hãy hỏi bác sĩ.

::: check chk:a2-10-fick-in-a-run
Một người chạy bộ dùng \qty{2.4}{L} oxygen trong một phút. Mỗi lít máu để lại \qty{150}{mL}. Cung lượng tim là bao nhiêu?
:::

::: check chk:a2-10-if-only-the-rate
Giả sử thể tích tâm thu và lượng oxygen để lại không thay đổi chút nào. Nhịp tim phải cao đến đâu để có \qty{2.55}{L/min} của 24 người đàn ông ấy?
:::
