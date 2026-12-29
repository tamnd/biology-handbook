---
title: Giữ yên điện thế
source: content/F5-mathematical-models-in-biology/11-the-spike/03-holding-the-voltage-still.md
source_hash: "7b5051b9"
translator: agent:f5-ch11
reviewed_by: ""
---

Một xung kết thúc trong ba phần nghìn giây. Điện thế mở các lối qua màng. Các lối mở cho ion đi qua. Các ion làm điện thế thay đổi.

Một vòng nguyên nhân như thế là một [[feedback-loop|vòng điều hoà ngược]]. Muốn hiểu nó, bạn phải cắt nó. Năm 1947, ở Mĩ, Kenneth Cole và George Marmont luồn một dây kim loại dài vào một sợi trục mực, và Cole dùng nó để giữ điện thế [@hodgkin1964]. Hodgkin, Huxley và Katz tự dựng thiết bị của mình ở Plymouth. Phương pháp này gọi là *kẹp điện thế* [@hodgkin1952clamp].

## Trả lại mỗi điện tích ngay lập tức

Ý tưởng gói trong một câu. *Điện tích nào đi qua màng thì lấy đi ngay qua một dây dẫn*. Khi đó điện thế đứng yên, và đồng hồ trên dây dẫn chỉ dòng điện của màng.

Hãy nhìn phương trình của điện thế, @eq:f5-11-voltage, khi $V$ được giữ yên. Vế trái bằng không. Còn lại là
$$ I_\mathrm{s} = g_\mathrm{Na}(V - E_\mathrm{Na}) + g_\mathrm{K}(V - E_\mathrm{K}) + g_\mathrm{L}(V - E_\mathrm{L}). $$
Bây giờ các điện thế là hằng số. Nếu dòng điện vẫn thay đổi theo thời gian, chỉ các độ dẫn mới có thể là nguyên nhân. @fig:f5-11-clamp-strip theo dõi một bước nhảy.

::: mechanism mech:f5-11-clamp (Một bước nhảy dưới kẹp điện thế)
1. *Nghỉ.* Bộ khuếch đại so điện thế bên trong với điện thế mà bạn yêu cầu. Hai bên bằng nhau, nên nó không gửi dòng nào.
2. *Bước nhảy.* Bạn yêu cầu thêm 56 mV. Trong vài micrô giây, bộ khuếch đại đưa điện tích lên lớp màng cho đến khi bên trong ở 56 mV.
3. *Lúc sớm.* Sodium đi vào. Bên trong lẽ ra tăng lên, nhưng bộ khuếch đại rút ra đúng lượng điện tích ấy. Đồng hồ chỉ một dòng *đi vào*, chẳng mấy chốc thì hết.
4. *Lúc muộn.* Potassium đi ra. Giờ bộ khuếch đại đưa điện tích vào. Đồng hồ chỉ một dòng *đi ra*, kéo dài chừng nào bạn còn giữ.

::: figure fig:f5-11-clamp-strip {fig=f5-11-clamp-strip width=1 alt="Bốn ô, mỗi ô có một mảnh màng và một đồ thị nhỏ của dòng điện cho đến lúc đó. 1: các kênh đóng, không có dòng. 2: điện thế nhảy lên 56 mili vôn, các kênh còn đóng. 3: ion sodium đi vào và đường cong tụt xuống dưới số không. 4: ion potassium đi ra, đường cong lên trên số không và ở lại đó."}
Một bước nhảy dưới kẹp điện thế. Các đồ thị nhỏ cho thấy dòng điện của màng từ lúc đầu đến thời điểm của mỗi ô, tính từ các phương trình của chương này cho một bước nhảy 56 mV; đi vào là hướng xuống.
:::
:::

## Hai dòng trong một đường ghi

Đường ghi là tổng của hai dòng. Để tách nó ra, các tác giả đổi nước. Họ thay phần lớn sodium bên ngoài bằng choline, một ion lớn mang một điện tích dương và không đi qua được. Dòng đi vào lúc sớm biến mất, còn dòng đi ra lúc muộn hầu như không đổi. Rồi một phép trừ cho phần còn lại: *đường ghi trong nước biển trừ đường ghi trong nước choline = dòng sodium.*

Có một phép kiểm tra thứ hai. Hãy giữ điện thế ở mức mỗi lúc một cao hơn. Ở $E_\mathrm{Na}$, lực đẩy lên sodium phải bằng không, và cao hơn mức ấy thì sodium phải chạy *ra ngoài*. Họ thấy đúng như vậy: dòng lúc sớm biến mất ở một điện thế và đổi chiều khi vượt qua đó. Khi bên ngoài ít sodium hơn, điểm đổi chiều nằm thấp hơn, và thấp hơn một lượng gần đúng như dự đoán [@hodgkin1952].

## Từ một dòng điện đến một độ dẫn

Khi mỗi dòng đã tách riêng, @def:f5-11-conductance cho ta độ dẫn.

::: example ex:f5-11-read-clamp (Đọc hai độ dẫn từ một đường ghi)
Dây thần kinh được giữ ở $V = \qty{56}{mV}$. Lúc 0,7 ms, dòng sodium đạt mức lớn nhất, $I_\mathrm{Na} = \qty{-1450}{\micro A/cm^2}$, trong đó dấu trừ nghĩa là đi vào. Lực đẩy là $56 - 115 = -59$ mV, nên
$$ g_\mathrm{Na} = \frac{\qty{-1450}{\micro A/cm^2}}{\qty{-59}{mV}} = \qty{24.6}{mS/cm^2}. $$
Lúc 8 ms, dòng potassium là $I_\mathrm{K} = \qty{1430}{\micro A/cm^2}$. Lực đẩy của nó là $56 + 12 = 68$ mV, nên
$$ g_\mathrm{K} = \frac{\qty{1430}{\micro A/cm^2}}{\qty{68}{mV}} = \qty{21.0}{mS/cm^2}. $$
Hai dòng chạy ngược chiều nhau, còn hai độ dẫn đều dương: độ dẫn cho biết một lối mở đến mức nào.
:::

Hodgkin và Huxley làm như thế với hết điện thế này đến điện thế khác, và họ tìm được bốn điều.

- Sau một bước nhảy lên, độ dẫn potassium tăng chậm, với đoạn đầu bằng phẳng, và ở lại trên cao chừng nào điện thế còn ở trên cao.
- Sau một bước nhảy trở lại, nó giảm ngay, không có đoạn đầu bằng phẳng.
- Độ dẫn sodium tăng nhanh hơn khoảng mười lần. Rồi nó lại giảm, mặc dù điện thế vẫn được giữ.
- Các độ dẫn đi theo *điện thế*. Dòng điện không ảnh hưởng đến chúng, như khung tiếp theo cho thấy.

::: evidence ev:f5-11-clamp (Cái gì mở các lối, điện thế hay dòng điện?)
*Câu hỏi.* Các độ dẫn thay đổi vì điện thế đã thay đổi, hay vì có dòng điện chạy?

*Phương pháp.* Các tác giả giữ điện thế của một sợi trục mực ở hết bước nhảy này đến bước nhảy khác và ghi dòng điện, trong nước biển và trong nước có choline thay cho phần lớn sodium [@hodgkin1952].

*Đối chứng.* Cùng một dây thần kinh được đo trong cả hai loại nước, lần này tiếp lần kia, ở cùng những điện thế được giữ.

*Kết quả.* Ở cùng một điện thế, dòng potassium có diễn biến gần như nhau dù có hay không có dòng sodium. Khi điện thế được đưa về mức nghỉ, cả hai độ dẫn trở lại giá trị thấp.

*Loại trừ.* Kết quả loại trừ khả năng các lối potassium mở vì sodium đã đi vào. Chỉ cần điện thế là đủ.

*Còn bỏ ngỏ.* Kẹp điện thế cho thấy trung bình của một diện tích màng lớn. Nó không cho biết các lối mở từng cái một, hay một lối chỉ mở hé.
:::

Điểm cuối cùng sẽ trở lại ở @sec:the-channels-came-later.

::: check chk:f5-11-why-clamp
Một người bạn đo dòng điện qua màng trong một xung tự do, để đọc các độ dẫn từ đó. Hai thứ nào thay đổi cùng một lúc khiến việc này khó? Kẹp điện thế lấy đi thứ nào?
:::

::: check chk:f5-11-turning-point
Ở điện thế được giữ là 130 mV, dòng lúc sớm chạy ra ngoài. Hãy giải thích bằng lực đẩy lên sodium. Độ dẫn sodium có trở thành âm không?
:::
