---
title: Bài tập
source: content/F5-mathematical-models-in-biology/11-the-spike/exercises.md
source_hash: "feab8967"
translator: agent:f5-ch11
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Các điện thế được tính từ mức nghỉ. Nếu đề bài không nói khác đi, hãy dùng các con số của @tbl:f5-11-constants và nhiệt độ 6,3 °C.

::: exercise exr:f5-11-m-gate {level=1 kind=computation}
Ở 50 mV, các tốc độ của cổng nhanh là $\alpha_m = 2.72$ và $\beta_m = 0.249$ trên mili giây.

1. Tính mức và hằng số thời gian của $m$.
2. Ở cùng điện thế, cổng chậm $n$ có hằng số thời gian 2,1 ms. $m$ nhanh hơn bao nhiêu lần?
:::

::: exercise exr:f5-11-dip {level=1 kind=computation}
Bốn mili giây sau một cú đẩy 15 mV, các độ dẫn là 0,0 cho sodium, 8,1 cho potassium và 0,3 mS/cm² cho kênh rò. Hãy dùng @eq:f5-11-pull để tính xem điện thế bị kéo về đâu. So với bảng kết quả chạy trong @sec:running-the-four-equations.
:::

::: exercise exr:f5-11-one-centimetre {level=1 kind=estimation}
Một đoạn sợi trục khổng lồ dài 1 cm và dày 0,5 mm. Một xung đưa vào 14,5 picômol sodium trên mỗi xăng-ti-mét vuông. Bao nhiêu mol đi vào, và đó là bao nhiêu ion?
:::

::: exercise exr:f5-11-poisoned {level=1 kind=context}
Một dây thần kinh được xử lí bằng tetrodotoxin rồi bị đẩy 30 mV. Hãy dự đoán diễn biến của điện thế, và gọi tên các dòng vẫn còn chạy. Điện thế trở lại nhanh hơn hay chậm hơn so với một màng không bao giờ thay đổi?
:::

::: exercise exr:f5-11-read-axon-17 {level=2 kind=data}
Ở sợi trục số 17, các tác giả đo được các mức và hằng số thời gian sau đây của cổng $n$ [@hodgkin1952].

| Điện thế được giữ, mV | Mức của $n$ | Hằng số thời gian, ms |
|---|---|---|
| 26 | 0,728 | 3,8 |
| 109 | 0,961 | 1,05 |

1. Đổi mỗi hàng thành hai tốc độ $\alpha_n$ và $\beta_n$.
2. Tính các tốc độ ấy từ các công thức.
3. Tốc độ nào khớp tốt hơn, và vì sao tốc độ kia khó đo?
:::

::: exercise exr:f5-11-sodium-rise {level=2 kind=data}
Lấy các tốc độ tăng từ bảng trong @sec:a-squid-with-a-giant-nerve [@hodgkin1949].

1. Vẽ chúng theo lượng sodium bên ngoài. Một đường thẳng đi qua gốc có mô tả chúng một cách thoả đáng không?
2. Với một nửa lượng sodium bên ngoài, $E_\mathrm{Na}$ giảm từ 115 xuống 98 mV. Ở 40 mV, lực đẩy lên sodium thay đổi bao nhiêu phần?
3. Dây thần kinh mất nhiều tốc độ hơn thế. Còn gì khác thay đổi khi xung tăng chậm hơn?
:::

::: exercise exr:f5-11-units-of-speed {level=2 kind=derivation}
Chứng tỏ rằng $\sqrt{Ka/(2\rho C)}$ là một tốc độ. (Một ôm là một vôn trên mỗi ampe, và một fara là một culông trên mỗi vôn.) Vì sao điện trở suất lớn hơn làm xung chậm hơn?
:::

::: exercise exr:f5-11-foot {level=2 kind=derivation}
Một cửa có bốn cổng như nhau, tất cả đều đóng lúc thời gian bằng không. Điện thế nhảy lên, và các tốc độ là $\alpha$ và $\beta$.

1. Từ @eq:f5-11-gate-curve, hãy chứng tỏ rằng $n$ gần bằng $\alpha t$ với thời gian ngắn.
2. Vậy lúc đầu phần cửa mở tăng ra sao?
3. Một cửa có một cổng có cho cùng đoạn đầu như thế, chỉ chậm hơn, hay không?
:::

::: exercise exr:f5-11-escape {level=2 kind=estimation}
Một con mực phải gửi một xung đi 20 cm dọc lớp áo của nó.

1. Việc này mất bao lâu ở tốc độ 20 mét trên giây?
2. Một con vật mạnh hơn cần thông điệp đến trong 5 ms. Nếu màng như nhau, sợi trục của nó phải dày bao nhiêu? Hãy bắt đầu từ sợi trục có bán kính 238 µm và tốc độ tính được 18,8 mét trên giây.
3. Nêu một lí do vì sao mười sợi trục mảnh đặt cạnh nhau không giúp được gì.
:::

::: exercise exr:f5-11-let-go {level=2 kind=context}
Một điện cực rút một dòng nhỏ đều đặn ra khỏi dây thần kinh, nên điện thế nằm 3,3 mV *dưới* mức nghỉ trong một thời gian dài. Rồi dòng ấy bị ngắt. Trong mô hình, một xung đầy đủ xuất hiện sau đó, mặc dù không ai đẩy điện thế lên. Hãy giải thích bằng các mức của $h$, $n$ và $m$ ở dưới mức nghỉ.
:::

::: exercise exr:f5-11-who-carries {level=2 kind=context}
Bạn ngờ rằng dòng *lúc muộn* do potassium mang chứ không do ion nào khác. Hãy thiết kế một thí nghiệm kẹp điện thế có thể cho thấy bạn sai. Mỗi kết quả có nghĩa gì?
:::

::: exercise exr:f5-11-brain-in-a-box {level=2 kind=context}
Một trang tin viết: "Một mô hình máy tính của một tế bào não với 200 con số tự do đã được khớp với các bản ghi của nó, và mô hình trùng với chúng. Vậy là các nhà khoa học nay đã biết tế bào ấy hoạt động ra sao." Hãy đánh giá câu này. So nó với những gì được khớp và những gì được dự đoán năm 1952.
:::

::: exercise exr:f5-11-dice {level=3 kind=computation}
Dựng một kênh potassium bằng xúc xắc. Bốn con xúc xắc là bốn cổng, tất cả đều đóng. Một lượt gieo là 0,4 ms ở một điện thế được giữ. Một cổng đang đóng mở ra nếu xúc xắc của nó ra mặt 1. Một cổng đang mở đóng lại nếu xúc xắc của nó ra mặt 6 *và* một đồng xu ra mặt ngửa. Cửa mở khi cả bốn cổng đều mở.

1. Chơi 20 lượt và vẽ đường ghi của kênh, mở hay đóng.
2. Làm mười lần, hoặc cùng mười người, rồi cộng các đường ghi. So một đường ghi với tổng.
3. Tính xác suất để cửa mở sau một thời gian dài, rồi so sánh.
:::

::: exercise exr:f5-11-weaken {level=3 kind=data}
Dùng tệp mô hình của bài thực hành, hoặc bảng tính của bạn, với một cú đẩy 15 mV.

1. Hạ $\bar g_\mathrm{Na}$ từng bước từ 120. Mỗi lần hãy ghi đỉnh của xung. Đỉnh thay đổi ra sao, và xung thất bại ở đâu?
2. Giờ đặt các độ dẫn về như cũ và cho một dòng đều đặn 5, 7 và 20 µA/cm². Đếm số xung trong 60 ms.
3. Kết quả nào là chuyện nhiều hay ít, và kết quả nào là chuyện có hay không?
:::

::: exercise exr:f5-11-own-words {level=3 kind=context}
Lấy danh sách những điều mà các phương trình năm 1952 không giải thích được, từ @sec:running-the-four-equations và @sec:the-channels-came-later. Chọn một điều. Viết một trang: người ta đã thấy gì, phần nào của mô hình là nguyên nhân, một mô hình tốt hơn cần gì, và phép đo nào sẽ kiểm tra nó. Khi nào thì bạn ngừng thêm các phần mới?
:::
