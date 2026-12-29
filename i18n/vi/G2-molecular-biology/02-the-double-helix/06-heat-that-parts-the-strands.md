---
title: Nhiệt tách hai mạch
source: content/G2-molecular-biology/02-the-double-helix/06-heat-that-parts-the-strands.md
source_hash: "eb028e23"
translator: agent:g2-ch02
reviewed_by: ""
---

Một ngăn thạch anh nhỏ đựng chất lỏng trong suốt đứng trong một chùm tia tử ngoại. Trong chất lỏng có một ít DNA. Một bộ phận nung làm nó ấm lên một độ, mọi người đợi mười phút, và ai đó ghi lại bao nhiêu ánh sáng đi qua. Rồi đến độ kế tiếp. Suốt nửa buổi sáng con số hầu như không nhúc nhích. Rồi DNA bắt đầu nuốt nhiều ánh sáng hơn, và vài độ sau thì sự thay đổi đã xong.

Tập F2 đã kể cho bạn điều gì xảy ra: hai mạch buông nhau ra. Các base nằm xếp chồng trong một chuỗi xoắn hấp thụ ít ánh sáng \qty{260}{nm} hơn chính những base ấy khi trôi tự do. Vậy độ hấp thụ cho biết còn bao nhiêu cặp đang đóng. Tổng cộng nó tăng khoảng 40 phần trăm [@marmur1962].

::: definition def:g2-02-dna-melting (Sự nóng chảy của DNA) {lean="none: a term for a change that heat makes"}
**Sự nóng chảy của DNA** là việc hai mạch của nó tách nhau ra vì nhiệt. *Nhiệt độ nóng chảy* $T_\text{m}$ là nhiệt độ mà ở đó độ hấp thụ đã tăng được một nửa. Nó thuộc về một DNA nhất định trong một dung dịch nhất định.
:::

Không liên kết nào của các chuỗi bị đứt, và chẳng có gì hoá lỏng. Chỉ có những lực yếu giữa hai mạch chịu thua.

## Đọc các đường cong

@fig:g2-02-melting cho thấy những đường cong như thế.

::: figure fig:g2-02-melting {fig=g2-02-melting width=1 alt="Hai biểu đồ. Phần a: độ hấp thụ theo nhiệt độ của DNA E. coli ở ba lượng muối. Mỗi đường cong dốc lên từ 1,0 đến khoảng 1,4. Chỗ dốc nằm gần 70 độ C với 0,01 mol muối trong một lít, gần 87 với 0,10 và gần 99 với 1,0. Phần b: 43 chấm nhiệt độ nóng chảy theo tỉ lệ của G và C, nằm sát một đường thẳng đi lên từ khoảng 80 đến khoảng 100 độ."}
(a) DNA của *Escherichia coli* với 0,01, 0,10 và 1,0 mol potassium chloride trong một lít. Độ hấp thụ là 1 với DNA lạnh, và đường gạch đánh dấu một nửa mức tăng. (b) Nhiệt độ nóng chảy của DNA từ 43 nguồn, tất cả trong cùng một dung dịch muối. Đường thẳng là đường mà các tác giả đưa ra. Các điểm đọc từ bài báo [@marmur1962].
:::

Phần (a) cho thấy cùng một DNA ba lần. Hãy đi theo đường gạch và đọc xuống dưới: khoảng \qty{70}{°C}, \qty{87}{°C} và \qty{99}{°C}. Với lượng muối gấp một trăm lần, nó nóng chảy ở nhiệt độ cao hơn gần ba mươi độ. Mỗi phosphate mang một điện tích âm, và hai mạch đẩy nhau ra. Trong nước muối, một đám mây ion dương tụ lại quanh chúng và làm yếu sức đẩy ấy.

Trong phần (b), lượng muối luôn như nhau, còn DNA thay đổi. Nhiều G và C hơn nghĩa là nhiệt độ nóng chảy cao hơn. Một phần là do liên kết hydrogen thứ ba, một phần là do các cặp G-C xếp chồng chắc hơn lên láng giềng [@nelson2021]. Julius Marmur và Paul Doty tìm được một đường thẳng cho DNA có từ 25 đến 75 phần trăm G và C [@marmur1962]. Dung dịch của họ có 0,2 mol ion natri trong một lít, ở pH 7.

::: example ex:g2-02-melting-temperature (Tiên đoán một nhiệt độ nóng chảy)
Quy tắc: bắt đầu từ \qty{69.3}{°C}, và cộng 0,41 độ cho mỗi phần trăm G và C.

*Chiều xuôi.* DNA của *E. coli* có 50,1 phần trăm G và C. Vậy $69.3 + 0.41 \times 50.1 = 89.8$. Đường cong của DNA ấy cho 90,5.

*Chiều ngược.* Một DNA chưa biết nóng chảy ở \qty{85.0}{°C} trong dung dịch này. Khi ấy $(85.0 - 69.3)/0.41 = 38.3$ phần trăm số base của nó là G hoặc C.

*Một lời cảnh báo.* Con số 69,3 thuộc về lượng muối này. Với ít muối hơn nhiều, bạn cần một con số khác, thấp hơn khoảng 20 độ. Và quy tắc được lập cho DNA dài. Những mẩu vài chục cặp nóng chảy ở nhiệt độ thấp hơn.
:::

## Vì sao đột ngột đến thế?

Nước đá tan ở một nhiệt độ, còn bơ mềm ra từng chút một. Về mặt này DNA gần với nước đá. Vì sao?

Hãy nghĩ đến một cặp đang đóng ở giữa một chuỗi xoắn dài. Nó nằm giữa hai láng giềng và xếp chồng lên cả hai. Để mở nó, bạn phải bẻ gãy các liên kết hydrogen của nó *và* mất hai chỗ xếp chồng. Một cặp nằm cạnh một cặp đã mở chỉ có một chỗ xếp chồng để mất, nên nó mở dễ hơn. Mỗi lần mở giúp cho lần sau. Vậy dưới một nhiệt độ nào đó gần như mọi cặp đều đóng, và cao hơn một chút thì gần như mọi cặp đều mở.

::: mechanism mech:g2-02-parting (Tách ra và tìm lại nhau)
Bốn bước của @fig:g2-02-parting, với một mẩu DNA được hâm nóng rồi để nguội trở lại.

1. **Đóng.** Ở nhiệt độ thấp hơn hẳn nhiệt độ nóng chảy, các cặp xếp chồng và đóng. Đây đó một cặp mở ra trong chốc lát rồi đóng lại.
2. **Một bọng.** Gần nhiệt độ nóng chảy, một đoạn có nhiều A và T mở ra trước. Những đoạn có nhiều G và C vẫn giữ ở hai bên.
3. **Tách rời.** Các bọng lớn lên và nhập vào nhau, và đoạn đóng cuối cùng buông ra. Hai mạch đơn trôi xa nhau, và cả hai vẫn còn trình tự của mình.
4. **Đóng lại.** Chất lỏng nguội xuống dưới nhiệt độ nóng chảy vài độ và ở yên đó. Phần lớn các lần gặp nhau của hai mạch chẳng đi đến đâu. Khi vài cặp gặp nhau theo đúng thứ tự, chúng giữ đủ lâu để các láng giềng cũng đóng lại, và chuỗi xoắn khép dần từ đó.

::: figure fig:g2-02-parting {fig=g2-02-parting width=1 alt="Bốn khung hình với cùng một mẩu DNA mười bốn cặp, G và C ở hai đầu, A và T ở giữa. Khung 1, đóng: mọi cặp đều nối. Khung 2, một bọng: sáu cặp ở giữa mở ra. Khung 3, tách rời: hai mạch đơn. Khung 4, đóng lại: bảy cặp phía dưới đã nối lại, và phần trên vẫn còn mở."}
Bốn bước tách ra và đóng lại. Hai mạch được vẽ phẳng, không có vòng xoắn.
:::
:::

Nếu bạn làm nguội chất lỏng thật nhanh, bước 4 không có thời gian. Các mạch vớ lấy bất cứ thứ gì ở gần, thường là một đoạn của chính mình, và mắc lại thành một mớ rối. Giữ ấm ở dưới nhiệt độ nóng chảy một chút thì tốt hơn, vì ở đó các cặp sai lại rời ra và chỉ những cặp đúng còn lại.

Nhiệt có xoá mất thông điệp của một gene không? Năm 1960 Julius Marmur và Dorothy Lane đun DNA có khả năng làm biến đổi vi khuẩn, như trong Chương 1, lên quá nhiệt độ nóng chảy của nó. Sau khi làm nguội nhanh, nó mất gần hết khả năng ấy. Sau khi làm nguội chậm, một phần đáng kể của khả năng ấy trở lại [@marmurlane1960]. Vậy thông điệp nằm trong mỗi mạch, và chỉ có bạn ghép là đã rời đi.

Nếu một mạch tìm được bạn ghép của mình trong nồi súp hàng triệu mạch khác, bạn có thể dùng một mạch để tìm mạch kia. Nhiều công cụ của Chương 13, Cắt và nối DNA, dựa vào điều này. [[polymerase-chain-reaction>|Phản ứng chuỗi polymerase]] của Tập F7 lặp lại các bước nóng và nguội khoảng ba mươi lần.

Còn trong tế bào của bạn? Ở \qty{37}{°C} DNA của bạn vẫn đóng. Thế mà mỗi tế bào phải mở nó ra để chép hoặc để đọc. Các protein mở mỗi lần một đoạn ngắn và trả cho việc ấy bằng năng lượng hoá học.

::: check chk:g2-02-two-samples
Hai mẫu DNA ở trong cùng một dung dịch. Mẫu X nóng chảy ở \qty{82}{°C} và mẫu Y ở \qty{94}{°C}. Mẫu nào có nhiều A và T hơn, và nhiều hơn khoảng bao nhiêu phần trăm?
:::

::: check chk:g2-02-steam
Có người nói: "Ở \qty{100}{°C} DNA luôn nóng chảy." Hãy dùng phần (a) của @fig:g2-02-melting để nói câu này thiếu điều gì.
:::
