---
title: Dịch bệnh
source: content/F5-mathematical-models-in-biology/10-epidemics/index.md
source_hash: "915ea2ac"
translator: agent:f5-ch10
reviewed_by: ""
---

::: figure fig:f5-10-opening-plate {fig=f5-10-opening-plate width=1 alt="Một đám đông gồm 763 hình người nhỏ xếp thành hàng, mỗi hình là một nam sinh của một trường nội trú. Khối 512 hình bên trái được tô kín và ghi là đã mắc bệnh. Khối 251 hình bên phải chỉ vẽ nét viền và ghi là không mắc."}
Mỗi hình là một nam sinh của một trường nội trú ở Anh vào tháng 1 năm 1978. Trong hai tuần, bệnh cúm đã tới 512 em. 251 em còn lại không mắc bệnh [@bmj1978; @outbreaks2019].
:::

Tháng 1 năm 1978, bệnh cúm vào một trường nội trú ở Anh. Ngày 22 tháng 1, ba nam sinh nằm giường. Bốn ngày sau con số ấy là 225, và vào ngày tệ nhất là 298. Rồi những chiếc giường vơi dần. Ngày 4 tháng 2 còn bốn em nằm giường, và đợt dịch đã qua.

Trường có 763 nam sinh, và 512 em đã mắc bệnh. 251 em kia sống dưới cùng những mái nhà ấy. Chỉ trong ít ngày, bệnh đã quét qua cứ ba em thì hai em. Vì sao nó dừng lại trước khi tới những em còn lại?

Trong một thời gian dài, người ta có hai câu trả lời. Hoặc là mầm bệnh yếu dần khi truyền từ người này sang người khác, hoặc là nó dừng khi không còn ai để lây. Ngôi trường làm khó câu trả lời thứ hai: còn lại rất nhiều nam sinh. Năm 1927, một nhà hoá học và một bác sĩ ở Edinburgh chỉ ra rằng không cần tới câu trả lời nào trong hai câu ấy [@kermack1927]. Ba chiếc ô và hai mũi tên là đủ để tạo ra một đợt dịch biết dâng lên, hạ xuống và kết thúc, với cùng một mầm bệnh từ ngày đầu tới ngày cuối, và với những người khoẻ mạnh còn lại.

Chương này dựng mô hình của họ, rồi làm một việc cũng có ích không kém: tìm xem mô hình sai ở đâu. Hãy nhớ một điều: các con số ở đây đếm người. Có đợt dịch chỉ là một tuần nằm giường với khuôn mặt nóng bừng, và có đợt cướp đi sinh mạng ở khắp các con phố.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ ba ô của một đợt dịch, viết phương trình của từng ô, và tự tay chạy chúng trong vài ngày;
- tìm ra ngưỡng: số người cảm nhiễm mà dưới đó một đợt dịch không thể lớn lên;
- nói vì sao số người bệnh quay đầu ở đỉnh dịch, và vì sao đợt dịch vẫn tiếp tục sau đỉnh;
- tính tỉ lệ người rốt cuộc sẽ mắc bệnh, bằng một chiếc máy tính bỏ túi;
- giải thích vì sao tiêm chủng cũng che chở những người không được tiêm, và tính tỉ lệ đủ để chấm dứt một đợt dịch trong mô hình;
- nói ba chiếc ô bỏ qua những gì, và kể một trường hợp mà một đường khớp tốt lại cho một dự báo sai.

## Bạn đã sẵn sàng chưa?

::: check chk:f5-10-ready
1. Một mẻ nuôi tăng trưởng với tốc độ \qty{0.25}{d^{-1}}. Thời gian nhân đôi của nó là bao nhiêu? (@sec:doubling-time-and-rate, Tập F1, Chương 12.)
2. Trong một mô hình vẽ bằng ô và mũi tên, ô là gì và mũi tên là gì? (Chương 1, Mô hình dùng để làm gì.)
3. Mỗi ngày, một phần bằng 0,25 số bệnh nhân của một khu bệnh được về nhà. Trung bình một bệnh nhân nằm lại bao lâu? (Chương 3, Tốc độ thay đổi.)
4. Đạo hàm của một hàm số lớn hơn 0 cho tới một ngày nào đó, rồi nhỏ hơn 0 sau ngày ấy. Điều gì xảy ra vào ngày đó? (Toán phổ thông.)
5. Số $x$ nào là nghiệm của $\ln x = -2$? (Toán phổ thông.)
:::

## Bản đồ của chương

::: figure fig:f5-10-chapter-map {fig=f5-10-chapter-map width=1 alt="Bảy trạm trên một con đường gồm hai hàng. Hàng trên: ba chiếc ô, ngưỡng bùng phát, đỉnh dịch, quy mô cuối cùng. Hàng dưới: trường học năm 1978, tiêm chủng, những gì bị bỏ qua."}
Bảy trạm. Hàng trên dựng mô hình. Hàng dưới đưa mô hình ra thế giới thật.
:::

## Hãy dự đoán

Hãy viết câu trả lời của bạn ra giấy trước khi đọc tiếp. Bạn sẽ gặp lại từng câu hỏi.

1. Lúc đầu, mỗi người bệnh lây cho hai người, và ai khỏi bệnh rồi thì an toàn. Cuối cùng bao nhiêu phần của một ngôi trường lớn sẽ mắc bệnh: một nửa, bốn phần năm, hay tất cả?
2. Số người bệnh đã lên tới đỉnh. Phần lớn các ca nhiễm đã xảy ra chưa?
3. Trong một thị trấn, cứ mười người thì ba người có miễn dịch. So với một thị trấn không ai có miễn dịch, số người mắc bệnh giảm bao nhiêu: đúng ba phần mười, nhiều hơn thế, hay chưa tới mức ấy?
