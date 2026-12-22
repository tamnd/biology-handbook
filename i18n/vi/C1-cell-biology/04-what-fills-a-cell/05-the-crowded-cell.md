---
title: Tế bào chật chội
source: content/C1-cell-biology/04-what-fills-a-cell/05-the-crowded-cell.md
source_hash: ed8a76d8
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy quay lại @fig:c1-04-opening ở đầu chương. Hình vẽ đúng tỉ lệ, và điều đầu tiên bạn nhận ra là gần như không có chỗ trống. Đây là nửa sai nhất của phỏng đoán ban đầu. Một ống nghiệm trong phòng thí nghiệm giữ protein của nó ở cỡ 1 đến \qty{10}{mg/mL}, một dung dịch trong và loãng. Bên trong một tế bào giữ các đại phân tử của nó ở \qty{300}{} đến \qty{400}{mg/mL} [@zimmerman1991]. Đặc như một khối thạch cứng, hay gấp một trăm lần dung dịch loãng trong ống nghiệm.

Ở nồng độ đó các phân tử lớn lấp đầy 20 đến 30 phần trăm của toàn bộ thể tích [@zimmerman1991]. **Sự chen chúc phân tử** là trạng thái này của tế bào: nhiều phân tử lớn đến thế trong ít chỗ đến thế nên một phần năm đến một phần ba chỗ bị chiếm, và không phân tử nào từng xa một hàng xóm. Nước tự do là phần còn lại, luồn lách giữa đám đông.

Đám đông chật đến mức nào? Một phép tính ngắn làm điều đó thành cụ thể.

::: estimate est:spacing (Các protein cách nhau bao xa?)
Một tế bào \qty{1}{\micro m^3} chứa khoảng 3 triệu protein (@est:protein-count). Chia đều thể tích ra, thì mỗi protein ở trong một hộp có thể tích
$$ \frac{\qty{1}{\micro m^3}}{\qty{3e6}{}} \approx \qty{3.3e-7}{\micro m^3}. $$
Cạnh của hộp đó là căn bậc ba, khoảng \qty{7}{nm}. Một protein cỡ trung bình rộng khoảng \qty{5}{nm}. Vậy khoảng cách từ protein này đến protein kế tiếp cỡ bằng kích thước của một protein. Chúng gần như chạm nhau.
:::

Điều này làm đổi hai thứ mà một tế bào phụ thuộc vào: một phân tử di chuyển nhanh thế nào, và hai phân tử đến được với nhau dễ thế nào.

## Sự chen chúc làm chậm các phân tử lớn

Ở Chương 2 một protein đi qua một tế bào nhỏ trong một phần nhỏ của giây, di chuyển bằng bước đi ngẫu nhiên qua nước. Nhưng nước của một tế bào thì không trong. Một phân tử lớn lên đường băng qua bào tương phải tìm lối đi qua đám đông, và điều này làm nó chậm lại. Chúng ta có thể đo tác động đó.

::: evidence ev:crowding-diffusion (Một protein có di chuyển chậm hơn trong tế bào so với trong nước không?)
*Câu hỏi.* Một protein đi lang thang nhanh thế nào trong bào tương của một tế bào sống, so với cùng protein đó trong nước?

*Phương pháp.* Elowitz và các cộng sự đưa một protein phát sáng, tức protein huỳnh quang xanh lục, vào *E. coli* sống. Họ chiếu sáng một mảng nhỏ của một tế bào và theo dõi ánh sáng lan trở lại nhanh thế nào khi các protein đi lang thang. Từ sự lan đó họ tìm ra hệ số khuếch tán bên trong tế bào.

*Đối chứng.* Cùng protein đó trong nước nguyên chất có một hệ số khuếch tán đã biết, lớn hơn nhiều, đo trong dung dịch trong.

*Kết quả.* Trong tế bào protein có hệ số khuếch tán khoảng \qty{7.7}{\micro m^2/s} [@elowitz1999]. Trong nước giá trị này lớn hơn khoảng mười lần. Nên protein đi lang thang chậm hơn khoảng mười lần ở bên trong tế bào.

*Loại trừ.* Nó loại trừ việc coi bên trong một tế bào như nước nguyên chất khi bạn tính xem các thứ di chuyển nhanh thế nào.

*Còn bỏ ngỏ.* Sự làm chậm không giống nhau với mọi phân tử. Một phân tử nhỏ bị cản ít hơn nhiều so với một phân tử lớn, bởi vì nó luồn qua các khe hở chặn phân tử lớn lại.
:::

Vậy đám đông hành xử như dòng xe đông. Một phân tử nhỏ, như một chiếc xe máy, vẫn qua được nhanh. Một phân tử lớn, như một chiếc xe tải, thì bị cản. Đây là vì sao tế bào có thể để các tín hiệu và nhiên liệu nhỏ di chuyển thoải mái trong khi các cỗ máy lớn của nó phần nào vẫn đứng yên.

::: figure fig:c1-04-crowd-diffusion {fig=c1-04-crowd-diffusion width=0.9 alt="Hai khung cùng tỉ lệ, mỗi khung có một đường đi ngẫu nhiên gấp khúc từ một chấm xuất phát. Bên trái, ghi là nước: đường đi thông thoáng và vươn xa. Bên phải, ghi là tế bào chất: cùng số bước, nhưng đường đi bị vây bởi nhiều hình xám của các phân tử lớn và ở gần chỗ xuất phát. Một đường đi của phân tử nhỏ ở bên phải vẫn luồn qua các khe hở và vươn gần xa như trong nước."}
Một phân tử lớn đi lang thang chậm hơn khoảng mười lần trong tế bào chất chật chội so với trong nước, bởi vì đám đông chặn lối của nó (@ev:crowding-diffusion). Một phân tử nhỏ, luồn qua các khe hở, bị làm chậm ít hơn nhiều. Cả hai đường đi có cùng số bước.
:::

## Sự chen chúc đẩy các phân tử lại gần nhau

Tác động thứ hai chạy theo chiều ngược lại, và nó giúp tế bào. Khi một phần năm đến một phần ba chỗ đã bị các phân tử lớn chiếm, thì mọi phân tử khác có ít chỗ để lang thang hơn. Trên thực tế đám đông đẩy các phân tử còn lại lại gần nhau và làm tăng tần suất chúng gặp nhau. Nên bất kì thay đổi nào giải phóng chỗ đều được ưu ái: hai phân tử nối thành một, một chuỗi lỏng cuộn thành một khối chặt, nhiều bản tụ lại thành một cỗ máy. Sự chen chúc làm cho tất cả những việc này xảy ra dễ hơn so với trong một ống nghiệm loãng [@ellis2001].

Đây là vì sao một phản ứng chậm chạp và nửa vời trong một ống nghiệm sạch lại có thể nhanh gọn và trọn vẹn bên trong một tế bào. Các nhà sinh học nghiên cứu phân tử trong ống nghiệm nay thêm một tác nhân chen chúc, một chất độn trơ, để đưa ống nghiệm gần hơn với trạng thái nhồi chặt của tế bào.

::: principle prin:crowding (Bên trong một tế bào thì chật chội, và sự chen chúc có ý nghĩa) {scope="the cytosol of living cells; the degree of crowding varies" evidence=ev:crowding-diffusion}
Các đại phân tử lấp đầy một phần năm đến một phần ba thể tích của bào tương. Sự chen chúc này làm chậm chuyển động của các phân tử lớn, chậm hơn nhiều so với của các phân tử nhỏ, và nó đẩy các phân tử lại gần nhau, nên sự gắn kết, sự cuộn và sự lắp ráp xảy ra dễ hơn so với trong một dung dịch loãng.
:::

Bây giờ phỏng đoán ban đầu đã được trả lời trọn vẹn. Một tế bào phần lớn là nước, đúng vậy, nhưng nó không phải một túi loãng. Nó là một đám đông dày đặc đang làm việc, và sự chen chúc không phải một phiền toái để bỏ qua. Nó là một phần của cách tế bào làm việc.

::: check chk:c1-04-small-vs-large
Trong @ev:crowding-diffusion một protein lớn bị đám đông làm chậm khoảng mười lần, nhưng một phân tử nhỏ thì ít hơn nhiều. Dùng hình ảnh dòng xe, hãy nói vì sao.
:::

::: check chk:c1-04-crowding-folding
Một protein cuộn từ một chuỗi lỏng thành một khối chặt. Sự cuộn làm nó chiếm ít chỗ hơn. Bạn mong sự chen chúc giúp hay cản trở sự cuộn? Hãy nêu lí do từ @prin:crowding.
:::
