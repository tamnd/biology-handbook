---
title: Con mực có dây thần kinh khổng lồ
source: content/F5-mathematical-models-in-biology/11-the-spike/01-a-squid-with-a-giant-nerve.md
source_hash: "e6e9db5b"
translator: agent:f5-ch11
reviewed_by: ""
---

Một con mực giật mình thì phóng giật lùi. Thân nó là một cái túi cơ, gọi là áo, chứa đầy nước biển. Cả lớp áo siết lại cùng một lúc, nước thoát ra qua một cái phễu hẹp ở phía trước, và con vật bay về phía ngược lại.

Mệnh lệnh đến qua những sợi thần kinh có kích thước khổng lồ. Vào thập niên 1930, John Zachary Young phát hiện rằng những sợi trong suốt nằm trong lớp áo, trông dễ lầm với mạch máu, là những sợi thần kinh đơn lẻ khởi động cú phóng [@keynes2005]. Sợi dài của một tế bào thần kinh, hay [[neuron>|neuron]], gọi là *sợi trục*. Những sợi trục mà Hodgkin và Bernard Katz dùng ở Plymouth dày từ 0,5 mm đến 0,7 mm [@hodgkin1949]. Cỡ đó bằng ruột của một cây bút chì bấm. Bạn có thể luồn một dây dẫn vào trong.

@fig:f5-11-squid-axon cho thấy dây thần kinh nằm ở đâu.

::: figure fig:f5-11-squid-axon {fig=f5-11-squid-axon width=1 alt="Hình a: một con mực dài 60 xăng-ti-mét nhìn từ trên xuống, tay và xúc tu ở bên trái, vây ở bên phải. Trong lớp áo, các dây thần kinh xoè ra như nan quạt từ hai điểm, và sợi dày nhất chạy về phía sau. Hình b: một đoạn sợi trục dày 0,5 mili mét, bên cạnh một ruột bút chì có cùng độ dày. Một ống thuỷ tinh dày 0,1 mili mét nằm trong sợi trục và nối với một đồng hồ đo, đầu kia của đồng hồ nằm trong nước biển."}
Con vật và dây thần kinh của nó. (a) Trong lớp áo, các dây thần kinh khổng lồ xoè ra như nan quạt từ hai điểm. Sợi ở sau cùng dày nhất. (b) Một đoạn sợi trục, vẽ đúng tỉ lệ bên cạnh ruột của một cây bút chì bấm, có điện cực thuỷ tinh năm 1939 ở bên trong. Các chùm dây được vẽ đơn giản hoá.
:::

::: organism org:f5-11-squid {organism=loligo-forbesii fig=fig:f5-11-squid-axon}
Kích thước: dài khoảng 60 cm [@schwiening2012]. Nơi sống: biển; những con vật trong chương này đến từ vùng biển ngoài khơi Plymouth. Cách sống: chạy trốn giật lùi bằng một tia nước. Vì sao nhà sinh học nghiên cứu nó: sợi trục khổng lồ của nó đủ dày để đặt một dây dẫn vào trong.
:::

## Một dây dẫn ở bên trong

Mùa hè năm 1939, Hodgkin và Huxley luồn một ống thuỷ tinh mảnh chứa nước muối vào dọc lòng một sợi trục như thế. Đồng hồ nối giữa ống và nước biển bên ngoài chỉ 45 mV, bên trong mang dấu âm. Đó là [[resting-potential>|điện thế nghỉ]]: một tế bào sống giữ bên trong ở điện thế thấp hơn bên ngoài.

Rồi họ kích thích dây thần kinh bằng một cú điện nhỏ và thấy xung, hay [[action-potential>|điện thế hoạt động]]. Trong khoảng một phần nghìn giây, điện thế vọt lên rồi trở lại. Xung đầu tiên được công bố cao 86 mV [@hodgkin1964].

Hãy làm phép cộng, vì phép cộng ấy chính là phát hiện. Bên trong bắt đầu ở -45 mV và tăng 86 mV. Vậy nó lên đến $-45 + 86 = +41$ mV. Trong một khoảnh khắc, bên trong mang dấu *dương*.

Lí thuyết cũ không cho phép điều này. Nó nói rằng màng lúc nghỉ chỉ cho potassium đi qua, còn trong một xung thì màng bị đánh thủng và cho mọi thứ đi qua. Một cái màng có lỗ thủng thì không có điện thế. Vậy xung phải leo đến số không rồi dừng ở đó. Bản tin ngắn trên tờ *Nature* ra tháng 10 năm 1939 [@hodgkin1939]. Lúc ấy chiến tranh đã nổ ra, và khoảng bảy năm trôi qua trước khi họ trở lại với con mực [@schwiening2012].

## Có thứ gì đó kéo nó lên

Cái gì có thể kéo bên trong lên trên số không? Hãy nhìn vào muối. Sợi trục chứa khoảng 350 mM potassium và 50 mM sodium, còn nước biển quanh nó chứa 10 mM potassium và 450 mM sodium [@hodgkin1964]. Ion potassium có xu hướng đi ra và ion sodium có xu hướng đi vào. Mỗi ion mang một điện tích dương.

Giả sử màng chỉ cho potassium đi qua. Vài ion đi ra, bên trong trở nên âm, và điện thế này giữ những ion còn lại. Với sodium thì ngược lại: vài ion đi vào, và dòng dừng ở một điện thế dương. Mỗi loại ion có một điện thế mà ở đó dòng vào bằng dòng ra. Nó gọi là [[nernst-potential>|điện thế Nernst]], và Tập F8 tính nó từ các nồng độ.

Từ đó có một ý tưởng kiểm tra được. Lúc nghỉ, màng mở chủ yếu cho potassium. Trong một xung, nó mở cho sodium. Nếu đúng như vậy, một dây thần kinh trong nước ít sodium hơn phải có xung thấp hơn và chậm hơn.

::: evidence ev:f5-11-sodium (Sodium từ bên ngoài có tạo ra xung không?)
*Câu hỏi.* Chiều cao của xung có phụ thuộc vào lượng sodium trong nước quanh dây thần kinh không?

*Phương pháp.* Hodgkin và Katz ghi xung bằng một điện cực đặt trong sợi trục. Họ trộn nước biển với một dung dịch đường có cùng áp suất thẩm thấu, nên nước chỉ còn một phần lượng sodium bình thường [@hodgkin1949].

*Đối chứng.* Mỗi lần đo nằm giữa hai lần đo trong nước biển bình thường, và dây thần kinh trở lại chiều cao ban đầu.

*Kết quả.* Bảng cho các giá trị trung bình. Với một nửa lượng sodium, đỉnh xung thấp hơn 21 mV, và điện thế tăng với khoảng một nửa tốc độ bình thường. Ở ba phần mười lượng sodium, bên trong hầu như không lên đến dấu dương. Điện thế lúc nghỉ chỉ đổi khoảng 2 mV.

*Loại trừ.* Nó loại trừ việc cả màng bị đánh thủng. Nó cũng loại trừ tác hại của nước đã pha, vì dây thần kinh hồi phục.

*Còn bỏ ngỏ.* Thí nghiệm không cho thấy chính dòng sodium, và không nói màng mở ra sao hay cái gì đóng nó lại.
:::

| Sodium bên ngoài, so với bình thường | 0,3 | 0,5 | 0,715 | 1 |
|---|---|---|---|---|
| Thay đổi của đỉnh, đo được | -44 mV | -21 mV | -9 mV | 0 |
| Thay đổi của điện thế sodium, tính ra | -30 mV | -17 mV | -8 mV | 0 |
| Tốc độ tăng lớn nhất, so với bình thường | 0,22 | 0,53 | 0,75 | 1 |

Hai hàng đầu cùng chiều và có cỡ gần nhau. Đỉnh của xung nằm dưới điện thế của sodium, vì các ion khác cùng lúc kéo nó xuống. Để nói kéo bao nhiêu, ta cần một phương trình.

::: check chk:f5-11-overshoot
Ở một sợi trục khác, bên trong lúc nghỉ ở -48 mV và xung cao 90 mV. Đỉnh nằm trên số không bao nhiêu? Lí thuyết cũ về sự đánh thủng sẽ dự đoán xung cao bao nhiêu?
:::
