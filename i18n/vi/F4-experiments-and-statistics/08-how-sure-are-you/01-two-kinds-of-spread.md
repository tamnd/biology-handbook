---
title: Hai kiểu độ tản
source: content/F4-experiments-and-statistics/08-how-sure-are-you/01-two-kinds-of-spread.md
source_hash: c2a752e6
translator: agent:f4-ch08
reviewed_by: ""
---

Đo chiều dài mười lá từ một cây, và mười con số tản ra. Có lá ngắn, có lá dài, và độ lệch chuẩn ở Chương 7 nói, tính chung, một lá riêng lẻ nằm cách trung bình bao xa. Giờ đo một nghìn lá. Các lá riêng lẻ tản ra cùng một mức như trước. Một cây có lá đa dạng thì có lá đa dạng dù bạn hái mười hay một nghìn, nên độ lệch chuẩn giữ nguyên xấp xỉ. Một mẫu lớn hơn ghim độ lệch chuẩn chặt hơn, nhưng không làm nó nhỏ đi. Đây là độ tản thứ nhất, độ tản của dữ liệu, và nó là một sự thật về các lá.

Có một độ tản thứ hai, và nó chẳng dính gì tới các lá cả. Nó là về trung bình của bạn. Mẫu mười của bạn cho một trung bình \qty{6.2}{cm}. Nếu bạn đi vòng quanh cây và hái một mười khác, bạn sẽ được một trung bình khác, có lẽ \qty{5.9}{cm} hoặc \qty{6.4}{cm}. Trung bình nhảy quanh từ mẫu này sang mẫu khác, và mức nó nhảy là độ tản thứ hai, độ tản của trung bình. Chính độ tản này, chứ không phải cái thứ nhất, nói bạn chắc đến đâu về trung bình thật.

Đây là phần làm nên việc. Độ tản của trung bình nhỏ lại khi mẫu lớn lên, còn độ tản của dữ liệu thì không. Trung bình của một nghìn lá nhảy quanh từ mẫu này sang mẫu khác ít hơn nhiều so với trung bình của mười, vì các giá trị cao và thấp giữa một nghìn triệt tiêu nhau và để lại một phần giữa vững hơn. @fig:f4-08-two-spreads đặt hai cái cạnh nhau: độ tản rộng của các lá riêng lẻ, như nhau ở mọi cỡ mẫu, và độ tản hẹp của trung bình, thắt lại khi mẫu lớn lên.

::: figure fig:f4-08-two-spreads {fig=f4-08-two-spreads width=0.85 alt="Ba hàng trên một thang ngang chung của chiều dài lá, tất cả đều cùng tâm trên trung bình thật. Hàng trên là một đám tản rộng các chiều dài lá riêng lẻ, mang nhãn lá riêng lẻ, độ tản không đổi theo cỡ mẫu. Hàng giữa là một đám chấm hẹp hơn, mỗi chấm là một trung bình của mười lá, mang nhãn trung bình của mười. Hàng dưới là một đám chặt, mỗi chấm là một trung bình của một trăm lá, mang nhãn trung bình của một trăm. Một mũi tên dọc bên cạnh viết trung bình ổn định dần khi mẫu lớn lên, còn các lá riêng lẻ tản ra như cũ."}
Hai độ tản trên một thang. Các lá riêng lẻ tản ra cùng một mức bất kể cỡ mẫu, nên độ lệch chuẩn không nhỏ lại. Trung bình của một mẫu tản ít hơn, và ít hơn nữa với một mẫu lớn hơn, nên ước đoán của bạn về trung bình thật tốt dần lên khi mẫu lớn lên.
:::

Vì sao trung bình ổn định còn các lá thì không? Hãy nghĩ trung bình như một cuộc kéo co. Mỗi lá kéo trung bình về phía chiều dài của chính nó. Trong một mẫu mười, một lá rất dài kéo mạnh, và trung bình chúi về phía nó. Trong một mẫu một nghìn, cùng cái lá dài ấy là một tiếng giữa một nghìn, và một lá ngắn ở đâu đó kéo lại, nên trung bình hầu như không nhúc nhích. Càng trung bình nhiều lá, các cái dị thường càng triệt tiêu, và trung bình mẫu càng nằm gần trung bình thật. Độ tản của trung bình nhỏ chính vì phép lấy trung bình san các gồ ghề.

::: check chk:f4-08-which-shrinks
Một nhà thực vật học đo chiều cao của 20 cây sồi con, rồi của 500 cây sồi con trong cùng khu rừng. Với mỗi đại lượng dưới đây, hãy nói nó xấp xỉ như nhau ở hai mẫu hay nhỏ hơn ở mẫu lớn hơn: (a) độ lệch chuẩn của chiều cao cây con; (b) trung bình mẫu có khả năng nằm cách trung bình thật của chiều cao mọi cây con bao xa.
:::

Chia tách này quan trọng vì hai độ tản trả lời hai câu khác nhau. Nếu một người đọc hỏi cây sồi con biến thiên bao nhiêu, câu trả lời là độ lệch chuẩn, và nó không phụ thuộc bạn đo bao nhiêu cây. Nếu một người đọc hỏi bạn chắc đến đâu về chiều cao trung bình, câu trả lời là độ tản thứ hai, và nó phụ thuộc rất nhiều vào số cây bạn đo. Một nghiên cứu 500 cây con không hơn một nghiên cứu 20 cây ở chỗ nói cho bạn cây con biến thiên bao nhiêu, nhưng nó tốt hơn nhiều ở chỗ nói trung bình. Hãy luôn hỏi câu hỏi nào đang trên bàn, vì cùng một dữ liệu trả lời cả hai, với các con số khác nhau.

::: example ex:f4-08-two-questions (Một mẫu, hai câu trả lời)
Một mẫu 25 con cá có khối lượng trung bình \qty{40}{g} và độ lệch chuẩn \qty{10}{g}. Với câu hỏi các con cá này biến thiên về khối lượng bao nhiêu, câu trả lời là độ lệch chuẩn, khoảng \qty{10}{g}, và nó cũng sẽ khoảng \qty{10}{g} ở một mẫu 2500 con cá. Với câu hỏi bạn chắc đến đâu về khối lượng trung bình, câu trả lời là độ tản của trung bình, mà phần sau tính ra là \qty{2}{g} cho mẫu này và chỉ \qty{0.2}{g} cho mẫu 2500. Cùng cá, cùng độ tản khối lượng, nhưng nắm trung bình chặt hơn nhiều một khi mẫu lớn.
:::

Phần sau đặt tên và một công thức cho độ tản thứ hai. Nó gọi là sai số chuẩn, và nó dựng từ độ lệch chuẩn và cỡ mẫu trong một bước ngắn.
