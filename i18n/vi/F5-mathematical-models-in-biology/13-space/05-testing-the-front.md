---
title: Kiểm tra mặt sóng
source: content/F5-mathematical-models-in-biology/13-space/05-testing-the-front.md
source_hash: "181747e3"
translator: agent:f5-ch13
reviewed_by: ""
---

Công thức cho 11 với chuột xạ hương. Đó chưa phải là chiến thắng. Ta đã *chọn* $D$ sao cho ra 11. Một phép kiểm tra công bằng đi theo chiều ngược lại. Ai đó đo $r$ ở một nơi, đo $D$ ở một nơi khác, tính ra tốc độ, và chỉ sau đó mới nhìn mặt sóng.

## Một mặt sóng trong kênh

*Tetrahymena* là một tế bào đơn độc, hình quả lê và phủ đầy lông biết đập. Nó đi lang thang và nó phân chia, đúng như mô hình của ta đòi hỏi. Năm 2014, Andrea Giometto và cộng sự cho nó chạy đua [@giometto2014].

::: evidence ev:f5-13-ciliate-front (Có biết được tốc độ trước cuộc đua không?)
*Câu hỏi.* Mặt sóng có chạy với $2\sqrt{rD}$ không, khi cả hai con số được đo trong những thí nghiệm khác?

*Phương pháp.* Trong năm kênh, tế bào được rải đều, nên không mặt sóng nào hình thành được. Số tế bào trong ba ngày cho biết tăng trưởng, $r = 4.9 \pm 0.5$ mỗi ngày. Những đoạn phim dài 12 phút trong bốn kênh khác cho đường đi của từng tế bào, và do đó cho sự lang thang, $D = 140 \pm 10$ xentimét vuông mỗi ngày. Với cuộc đua, tế bào được đặt ở một đầu của những kênh dài 2 mét [@giometto2014].

*Quan sát.* Sáu kênh chạy đua, tất cả được nạp theo cùng một cách, và mật độ dọc mỗi kênh được đo trong bốn ngày.

*Kết quả.* Công thức nói $2\sqrt{4.9 \times 140} = 52$ xentimét mỗi ngày. Sáu mặt sóng chạy với 46 đến 58 xentimét mỗi ngày, và trung bình của chúng là 52.

*Loại trừ.* Rằng công thức chỉ nhắc lại những gì đã được đặt vào. Không tốc độ mặt sóng nào được dùng để tìm $r$ hay $D$.

*Còn bỏ ngỏ.* Sáu mặt sóng khác nhau, và phương trình không có chỗ cho điều đó. Một mô hình trong đó mỗi tế bào phân chia và chết một cách ngẫu nhiên cho ra những khác biệt như vậy. Chúng quan trọng đến đâu với động vật hoang dã thì một cái kênh không trả lời được.
:::

## Trở lại với chuột xạ hương

Với chuột xạ hương, không ai làm ra được sáu châu Âu. Tốc độ tăng trưởng được ước tính ở nhiều nước, từ 0,2 đến 1,1 mỗi năm. Hai ước tính của $D$ là 51 kilômét vuông mỗi năm ở Hà Lan và 230 ở Phần Lan [@shanafelt2023]. Một cặp thứ ba, $r = 1.39$ và $D = 22.97$, cho 11,3 kilômét mỗi năm, đúng nhịp của mặt sóng đến chữ số cuối cùng. Chúng tôi không tìm được liệu chính $D$ này có được tính ra từ mặt sóng hay không, nên chúng tôi để cặp ấy sang một bên.

::: example ex:f5-13-muskrat-range (Một dự đoán rộng)
Hãy lấy góc chậm và góc nhanh. Với $r = \qty{0.2}{1/yr}$ và $D = \qty{51.2}{km^2/yr}$:
$$ v = 2\sqrt{\qty{0.2}{1/yr} \times \qty{51.2}{km^2/yr}} = \qty{6.4}{km/yr}. $$
Với $r = \qty{1.1}{1/yr}$ và $D = \qty{230}{km^2/yr}$:
$$ v = 2\sqrt{\qty{1.1}{1/yr} \times \qty{230}{km^2/yr}} = \qty{31.8}{km/yr}. $$
Đường thẳng của @fig:f5-13-radius lên 11,3 mỗi năm, tức nằm bên trong khoảng ấy.
:::

Hãy so hai phép kiểm tra. Phép thử với tế bào rất dễ thất bại, và nó đã không thất bại. Phép thử với chuột xạ hương yếu hơn, vì một khoảng rộng thì khó mà trượt. Mô hình *có thể* giải thích cuộc tiến quân đều đặn. Nó chưa cho thấy vì sao nhịp là 11 chứ không phải 20.

## Khi công thức thất bại

Thất bại nổi tiếng nhất là một cây sồi. Sau kỉ băng hà gần nhất, sồi trở lại miền bắc nước Anh. Năm 1899, Clement Reid chỉ ra rằng một cây sồi có lẽ đã phải đi trọn sáu trăm dặm, và nếu không có trợ giúp từ bên ngoài thì việc ấy mất chừng một triệu năm [@lewisspread]. Băng thì mới tan cách đây ít hơn thế rất nhiều. Câu đố này mang tên *nghịch lí Reid*.

::: estimate est:f5-13-oak-steps (Một quả sồi phải đi xa bao nhiêu?)
Một rừng sồi phải đi 1 000 kilômét trong 300 thế hệ, tức 3,33 kilômét mỗi thế hệ. Giả sử trên đất trống mỗi cây sồi để lại 1 000 cây sồi trưởng thành. Đó là một phỏng đoán rộng rãi. Tốc độ tăng trưởng khi ấy là $\ln 1000 = 6.9$ mỗi thế hệ. Hãy đảo $v = 2\sqrt{rD}$ lại:
<!-- bhb:allow U003 the numbers are per generation, in kilometres -->
$$ D = \frac{v^2}{4r} = \frac{3.33^2}{4 \times 6.9} = 0.40. $$
Đơn vị là kilômét vuông mỗi thế hệ, nên bước đi thường gặp trong một thế hệ là $\sqrt{2 \times 0.40} = 0.9$ kilômét. Vậy quả sồi *điển hình* phải mọc thành cây ở cách cây mẹ gần một kilômét. Quả sồi thì rơi ngay dưới gốc.
:::

Chỗ sai nằm ở từ *điển hình*. Khuếch tán dựa vào nhiều bước nhỏ. Một con chim giẻ cùi mang một quả sồi đi rất xa rồi quên nó, hoặc một trận lũ làm việc ấy. Chuyện này xảy ra với một quả trong hàng nghìn quả, và quả ấy mở ra một khu rừng mới ở xa phía trước mặt sóng. James Clark và cộng sự cho thấy vài bước dài có thể giải câu đố [@clark1998]. Bước đi trung bình hầu như không đổi, còn mặt sóng đi nhanh hơn nhiều.

Vậy hãy xem từng giả định một.

| Nếu trên thực tế | thì mặt sóng | vì |
| --- | --- | --- |
| vài cá thể nhảy rất xa | chạy nhanh hơn, và có thể tăng tốc | các nhóm mới bắt đầu ở xa phía trước |
| một nhóm nhỏ bị chết hết (hiệu ứng Allee của Chương 5) | chạy chậm hơn, hoặc đứng yên | vài con ở phía trước không tăng lên |
| người ta đếm những con vật nguyên vẹn, và ngẫu nhiên có phần của nó (Chương 12, Những con số nhỏ) | chạy chậm hơn một chút | không có một phần mười con chuột nào ở xa phía trước |

Vì thế một mặt sóng nhanh hơn $2\sqrt{rD}$, với các con số được đo tốt, cho bạn biết một điều: hãy tìm kẻ mang chúng đi.

::: check chk:f5-13-was-it-a-test
Một nhóm khớp $r$ và $D$ với bản đồ của một loài bọ cánh cứng đang lan, cho đến khi mặt sóng có đúng tốc độ. Rồi họ viết rằng mô hình dự đoán tốt sự lan rộng ấy. Câu này sai ở đâu, và bạn sẽ yêu cầu họ đo gì?
:::

::: check chk:f5-13-faster-front
Một loài cây thuỷ sinh lan dọc các con sông nhanh gấp ba lần $2\sqrt{rD}$. Hãy nêu hai lời giải thích và một quan sát có thể phân biệt chúng.
:::
