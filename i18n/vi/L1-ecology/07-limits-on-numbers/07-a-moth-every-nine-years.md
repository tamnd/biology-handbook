---
title: Loài bướm chín năm một lần
source: content/L1-ecology/07-limits-on-numbers/07-a-moth-every-nine-years.md
source_hash: "8ed8190b"
translator: agent:l1-ch07
reviewed_by: ""
---

Trong một mùa hè bình thường, những cây thông rụng lá ở các thung lũng cao trên dãy Alps có màu xanh nhạt. Rồi đến một mùa hè mà cả sườn núi ngả nâu vào tháng 7, như thể một đám cháy vừa đi qua. Dưới mỗi cành treo đầy sâu non của một loài bướm đêm nhỏ màu xám, bướm chồi thông rụng lá, *Zeiraphera griseana*. Chúng ăn lá kim của cây thông rụng lá, *Larix decidua*. Giữa các trận bùng phát, cả một cây có thể chỉ có một con sâu, còn trong một trận bùng phát là 30 000 con [@esper2007]. Phần lớn cây vẫn sống. Vài năm sau, lại khó tìm ra sâu.

## Mười hai thế kỉ trong gỗ

Làm sao đếm được sâu ở năm 1000? Bạn đọc cây. Một cây thông mất lá kim vào mùa hè không tạo được gỗ đặc trong những tuần tiếp theo, và vòng gỗ của năm đó cho thấy điều ấy. Jan Esper và cộng sự đo gỗ của 180 cây thông rụng lá từ bốn nơi ở Thuỵ Sĩ, trong đó có những xà nhà cũ. Họ so các vòng gỗ với những năm mà sâu đã được đếm. Gỗ đi ngược về đến năm 832. Họ tìm thấy 123 trận bùng phát cho đến năm 1981, trung bình cách nhau 9,3 năm. Khoảng cách dài nhất là 20 năm [@esper2007].

Những mùa hè nâu trở lại suốt hơn 1 100 năm, qua những thế kỉ ấm và lạnh. Thời tiết không có cuốn lịch như vậy. Vậy cái gì có?

## Một giới hạn đến muộn

Mô hình logistic không làm được điều này, vì ở đó số cá thể lên đến $K$ rồi đứng lại. Ta hãy đổi đúng một điều, và để sự tăng trưởng phản ứng với mức đông của năm trước. Hãy lấy một quy tắc tính tay, với những con số được đặt ra. Mỗi năm số cá thể được nhân với một hệ số. Hệ số là 2 khi mức đông được tính đến dưới 50, là 1 khi từ 50 đến 100, và là một nửa khi trên 100. Ở hàng thứ nhất, mức đông được tính đến là của chính năm đó. Ở hàng thứ hai, đó là mức đông của năm trước. Cả hai bắt đầu với 10, sau một năm cũng có 10.

| Năm | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Không có độ trễ | 10 | 20 | 40 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 |
| Có độ trễ một năm | 10 | 20 | 40 | 80 | 160 | 160 | 80 | 40 | 40 | 80 | 160 | 160 |

Hãy tự làm bước từ năm 4 sang năm 5 ở hàng thứ hai. Có 160 cá thể, và năm trước có 80. Vậy hệ số là 1, và số cá thể vẫn là 160. Ở bước tiếp theo, năm trước có 160, hệ số là một nửa, và số cá thể giảm xuống 80. Nó còn giảm thêm một năm nữa khi đám đông đã hết, vì quy tắc vẫn nhìn vào năm trước. Vì thế con số lên xuống giữa 40 và 160, cứ sáu năm lại có một đỉnh.

Khi sự tăng trưởng của một quần thể phụ thuộc vào mật độ của nó ở một thời điểm trước đó, ta gọi đó là **phụ thuộc mật độ có độ trễ**. Độ trễ không phải lúc nào cũng tạo ra chu kì. Nếu lực đẩy nhẹ, các lần lên xuống tắt dần.

## Cái gì mang độ trễ đến?

Phải có một thứ gì đó mang kí ức về đám đông của năm ngoái. Ở rừng thông rụng lá có hai ứng viên. Ứng viên thứ nhất là một nhóm ong nhỏ. Ong cái đẻ một trứng vào trong hoặc lên trên con sâu, và ong non ăn con sâu từ bên trong. Mỗi con sâu chết có thể cho một con ong, nhưng phải đến năm sau. Ứng viên thứ hai là cái cây: sau một trận bùng phát, lá kim của nó có thể là thức ăn kém trong vài năm.

Peter Turchin và cộng sự thử các mô hình thuộc cả hai kiểu với số đếm. Một mô hình có ong giải thích được 90 phần trăm biến thiên trong sự tăng trưởng của bướm từ năm này sang năm khác. Đưa thêm chất lượng lá kim vào chỉ cải thiện mô hình một chút [@turchin2003]. Nhưng một mô hình khớp chưa phải là một phép thử. Chúng tôi không biết phép thử nào trong đó người ta đưa hết ong ra khỏi cả một thung lũng. @fig:l1-07-budmoth-cycle vẽ một vòng có ong.

::: mechanism mech:l1-07-budmoth (Một trận bùng phát tự kết thúc muộn)
1. Có ít sâu và ít ong. Phần lớn sâu sống sót, và mỗi năm số sâu được nhân với một hệ số lớn.
2. Sâu nhiều đến mức ăn trụi lá kim. Ong tìm thấy con mồi ở khắp nơi, và số ong cũng tăng, chậm hơn một năm.
3. Bây giờ ong nhiều đến mức phần lớn sâu mang một con ong non. Số sâu giảm mạnh.
4. Khi còn ít sâu, phần lớn ong không tìm được chỗ đẻ trứng, và số ong cũng giảm. Lá kim lại xanh, và bước 1 tiếp theo.

::: figure fig:l1-07-budmoth-cycle {fig=l1-07-budmoth-cycle width=1 alt="Bốn ô, mỗi ô có một cành thông rụng lá. Ô a, cả hai đều ít: cành xanh, hai con sâu và một con ong. Ô b, lá kim bị ăn: cành nâu, tám con sâu và ba con ong. Ô c, ong đuổi kịp: cành có ít lá kim, bốn con sâu và tám con ong. Ô d, cả hai đều hiếm: cành có lá kim xanh, một con sâu và hai con ong."}
Một vòng của chu kì, dưới dạng hình vẽ. Số ong đi theo số sâu với một độ trễ. Con sâu dài khoảng 1 cm, và những con ong bên cạnh được vẽ quá lớn.
:::
:::

## Rồi nó dừng lại

Sau năm 1981, cuốn lịch không còn đúng nữa. Mùa hè nâu đáng lẽ đến vào khoảng năm 1990 đã không đến. Số sâu vẫn lên xuống cứ tám hay chín năm một lần, nhưng ở mức thấp đến nỗi các sườn núi vẫn xanh. Năm 2017 và 2018, nhiều cây thông rụng lá lại ngả nâu [@buntgen2020].

Điều gì đã thay đổi? Nghi phạm đầu tiên là hơi ấm. Mùa đông ấm có thể giết trứng, mùa xuân ấm có thể làm sâu nở lệch thời gian với lá kim, và những nơi tốt nhất có thể dời lên cao trên sườn núi [@buntgen2020]. Điều nào cũng khớp với khoảng trống ấy. Điều nào đã gây ra nó, và vì sao loài bướm trở lại, vẫn còn bỏ ngỏ.

Bạn đã biết một trường hợp khác về giới hạn đến muộn. Tập E1 kể về đàn tuần lộc trên đảo St Matthew, tăng lên khoảng 6 000 con rồi sụp xuống 42 con [@klein1968]. Địa y bị ăn nhanh hơn nó mọc, nên thức ăn của một mùa đông phụ thuộc vào đàn tuần lộc của tất cả những năm trước. Chương 9, Kẻ ăn và kẻ bị ăn, đi tiếp với kẻ săn mồi và con mồi của chúng.

::: check chk:l1-07-delay-step
Hãy dùng quy tắc có độ trễ của bảng. Một năm có 60 cá thể, và năm trước đó có 30. Ba năm tiếp theo có bao nhiêu?
:::

::: check chk:l1-07-stopped-cycle
Một sinh viên viết: "Các trận bùng phát dừng lại sau năm 1981 khi trời ấm lên, vậy hơi ấm đã chấm dứt chu kì." Phần nào là một quy luật quan sát được và phần nào là một nguyên nhân? Hãy nêu một phát hiện có thể nói ngược lại nguyên nhân ấy.
:::
