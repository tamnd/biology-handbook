---
title: Sự chen chúc làm gì
source: content/F1-biology-by-the-numbers/06-crowds/04-what-crowding-does.md
source_hash: adbc920e
translator: agent:f1-ch06
reviewed_by: ""
---

Một khoảng cách vài nanômét không phải một sự thật vô dụng. Nó định cách một phân tử di chuyển và tần suất hai phân tử gặp nhau, mà đó là hai điều một tế bào sống nhờ vào. Hãy bắt đầu với chuyển động. Một protein đi được bao xa, trung bình, trước khi nó đâm vào một phân tử khác? Khoảng cách này là quãng đường tự do trung bình, và nó suy ra từ mật độ số và kích thước của mục tiêu.

::: estimate est:f1-06-mean-free-path (Một protein đi bao xa trước khi gặp một phân tử khác?)
Một phân tử đang di chuyển quét ra một cái ống. Nó đi cho đến khi cái ống bắt được tâm của một phân tử khác nằm trong diện tích mục tiêu $\sigma$. Quãng đường tự do trung bình là một trên mật độ số nhân với diện tích ấy, $\lambda = 1/(n\sigma)$. Mật độ số của protein là khoảng \qty{4e24}{1/m^3} (đó là \qty{4e21}{} trong một lít từ @est:f1-06-water-per-protein). Lấy diện tích mục tiêu là $\sigma \approx \qty{7.9e-17}{m^2}$, tức $\pi$ nhân với bình phương đường kính protein \qty{5}{nm}. Khi đó
$$ \lambda = \frac{1}{n\sigma} = \frac{1}{\qty{4e24}{1/m^3} \times \qty{7.9e-17}{m^2}} \approx \qty{3e-9}{m} = \qty{3}{nm}. $$
Vậy một protein đi khoảng \qty{3}{nm}, chưa tới một bề rộng protein, trước khi nó gặp một phân tử lớn khác. Đếm cả các phân tử nhỏ hơn thì quãng đường tự do còn ngắn hơn nữa. Một protein chẳng bao giờ có một quãng chạy thông thoáng.
:::

Đây là một kết quả [[order-of-magnitude]], một [[fermi-estimate]] nhanh thuộc loại chạy xuyên suốt tập này, và bài học của nó rõ ràng. Một phân tử lớn trong một tế bào không thể di chuyển theo đường thẳng cho đến cả bề rộng của chính nó. Nó phải len, dừng rồi lại đi, và lùi lại, qua một đám đông chẳng bao giờ xa quá một bước. @fig:f1-06-crowd-path cho thấy hai trường hợp cạnh nhau: một bước đi thông thoáng trong nước trong, và cùng số bước ấy bị đám đông vây kín.

::: figure fig:f1-06-crowd-path {fig=f1-06-crowd-path width=0.9 alt="Hai khung ở cùng tỉ lệ, mỗi khung có một đường đi ngẫu nhiên gấp khúc bắt đầu từ một chấm. Khung bên trái, ghi nước, có một đường thông thoáng lang thang xa khỏi điểm xuất phát qua khoảng trống trong. Khung bên phải, ghi bên trong một tế bào, có cùng số bước nhưng đường đi bị vây kín bởi nhiều hình protein xám và nằm gần điểm xuất phát. Một đường thứ hai, mảnh hơn, bên phải, ghi một phân tử nhỏ, luồn qua các khe và đi xa hơn nhiều so với phân tử lớn."}
Cùng một bước đi trong nước trong và trong đám đông. Một phân tử lớn bị đám đông cản lại và nằm gần điểm xuất phát; một phân tử nhỏ luồn qua các khe và đi được xa hơn nhiều. Cả hai bước đi có cùng số bước.
:::

Bạn có thể đo sự chậm lại, và việc đó đã được làm. Nếu bạn quan sát một protein phát sáng lan qua một tế bào sống và qua nước trong, tế bào làm nó chậm lại khoảng mười lần.

::: evidence ev:f1-06-diffusion (Một protein có di chuyển chậm hơn bên trong một tế bào so với trong nước không?)
*Câu hỏi.* Một protein lang thang nhanh thế nào trong tế bào chất của một tế bào sống, so với cùng protein ấy trong nước trong?

*Phương pháp.* Elowitz và cộng sự đưa protein huỳnh quang xanh vào *E. coli* sống, chiếu sáng một mảng nhỏ của một tế bào, và quan sát ánh sáng lan trở lại nhanh thế nào khi protein lang thang. Từ sự lan toả họ tìm ra hệ số khuếch tán bên trong tế bào [@elowitz1999].

*Đối chứng.* Cùng protein ấy trong nước thường có một hệ số khuếch tán đã biết, lớn hơn nhiều, đo trong dung dịch trong, nên hai giá trị có thể đặt cạnh nhau.

*Kết quả.* Bên trong tế bào protein có hệ số khuếch tán khoảng \qty{7.7}{\micro m^2/s}. Trong nước giá trị lớn hơn khoảng mười lần. Vậy protein lang thang chậm hơn khoảng mười lần trong tế bào chen chúc.

*Loại trừ.* Nó loại trừ việc coi bên trong một tế bào như nước thường khi bạn tính một phân tử lớn di chuyển nhanh thế nào.

*Còn bỏ ngỏ.* Sự chậm lại không giống nhau với mọi phân tử. Một phân tử nhỏ bị cản ít hơn nhiều, bởi nó luồn qua các khe vốn chặn một phân tử lớn.
:::

Vậy đám đông hành xử như dòng xe cộ dày đặc. Một phân tử nhỏ, như một chiếc xe máy, vẫn luồn qua các khe và đi qua nhanh. Một phân tử lớn, như một chiếc xe tải, thì bị cản lại. Điều này cho một tế bào giữ các tín hiệu nhỏ và nhiên liệu của nó di chuyển tự do trong khi các cỗ máy lớn của nó nằm ít nhiều yên một chỗ.

Hiệu ứng thứ hai của sự chen chúc chạy theo chiều ngược lại, và nó giúp tế bào. Khi một phần tư căn phòng đã bị chiếm, mỗi phân tử có ít chỗ hơn để rong ruổi. Trên thực tế đám đông ép phần còn lại lại với nhau và làm tăng tần suất chúng gặp nhau. Vậy bất cứ thay đổi nào giải phóng chỗ đều được ưu ái: hai phân tử nhập thành một, một chuỗi lỏng cuộn thành một khối chặt, nhiều bản tụ lại thành một cỗ máy. Mỗi điều trong số này trả chỗ lại cho đám đông, và sự chen chúc làm tất cả chúng xảy ra dễ dàng hơn so với trong một ống loãng [@ellis2001].

Đây là vì sao một phản ứng chậm chạp và nửa vời trong một ống nghiệm sạch có thể nhanh lẹ và trọn vẹn bên trong một tế bào. Các nhà sinh học nghiên cứu phân tử trong ống nay thêm một chất độn trơ, một tác nhân chen chúc, để đưa cái ống gần hơn với trạng thái đóng chặt của tế bào [@ellis2001].

::: principle prin:f1-06-crowding (Một tế bào thì chen chúc, và sự chen chúc vừa làm chậm vừa gom lại) {scope="tế bào chất của các tế bào sống; mức độ chen chúc thay đổi theo tế bào và trạng thái của nó" evidence=ev:f1-06-diffusion}
Các đại phân tử lấp đầy một phần năm đến một phần ba thể tích của tế bào chất, nên khoảng cách trung bình giữa các phân tử lớn chỉ vài nanômét. Sự chen chúc này làm chậm chuyển động của các phân tử lớn nhiều hơn hẳn so với của các phân tử nhỏ, và nó ép các phân tử lại với nhau, khiến sự gắn kết, cuộn gập và lắp ráp xảy ra dễ dàng hơn so với trong một dung dịch loãng.
:::

Giờ bức tranh đã trọn vẹn. Một tế bào chủ yếu là nước xét theo số đếm, thế mà nó là một đám đông đặc xét theo chỗ mà các phân tử lớn của nó chiếm. Đám đông không phải một lỗi trong một hình vẽ cần được xoá đi. Nó làm chậm các cỗ máy lớn, tăng tốc các cuộc gặp, và là một phần của cách tế bào vận hành được chút nào.

::: check chk:f1-06-traffic
Một protein lớn bị đám đông làm chậm khoảng mười lần, nhưng một phân tử nhỏ thì ít hơn nhiều. Dùng bức tranh xe cộ, hãy nói vì sao hai phân tử bị cản lại khác nhau đến vậy.
:::

::: check chk:f1-06-folding
Một protein cuộn gập từ một chuỗi lỏng thành một khối chặt, vốn chiếm ít chỗ hơn. Từ @prin:f1-06-crowding, bạn có trông đợi sự chen chúc giúp sự cuộn gập hay cản trở nó? Hãy nêu lí do của bạn.
:::
