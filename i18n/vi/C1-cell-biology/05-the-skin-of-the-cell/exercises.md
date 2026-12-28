---
title: Bài tập
source: content/C1-cell-biology/05-the-skin-of-the-cell/exercises.md
source_hash: 206be638
translator: ""
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy viết các con số cùng đơn vị của chúng, và với mỗi kết quả hãy tự hỏi: điều này có thể đúng với một tế bào sống không?

::: exercise exr:oil-and-soap {level=1 kind=context}
Bạn lắc dầu và nước trong một cái lọ và dầu tụ lại thành các giọt. Bạn thêm một giọt nước rửa chén rồi lắc lại, và dầu vỡ ra thành một đám giọt nhỏ không lắng xuống. Hãy dùng các từ lưỡng cực, ưa nước và kị nước để giải thích, trong ba câu, xà phòng làm gì với dầu.
:::

::: exercise exr:count-a-patch {level=1 kind=computation}
Một lipid chiếm một diện tích \qty{0.643}{nm^2} trên một mặt của lớp kép [@kucerka2011].

1. Có bao nhiêu lipid trong một mặt của một mảng \qty{0.5}{\micro m} nhân \qty{0.5}{\micro m}?
2. Có bao nhiêu trong toàn bộ lớp kép của mảng đó?
3. Một tế bào động vật nhỏ có bề mặt gần \qty{1000}{\micro m^2}. Có khoảng bao nhiêu lipid trong màng của nó?
:::

::: exercise exr:protein-crosses {level=1 kind=computation}
Một protein màng trôi với $D = \qty{0.01}{\micro m^2/s}$. Hãy dùng bước đi hai chiều, $r^2 = 4Dt$.

1. Nó trôi được bao xa trong 10 phút?
2. Nó cần bao lâu để trôi \qty{10}{\micro m}, băng qua bề mặt của một tế bào?
3. Một lipid có $D = \qty{1}{\micro m^2/s}$. Nó trôi được bao xa trong cùng 10 phút ấy?
:::

::: exercise exr:read-the-strip {level=1 kind=data}
@fig:c1-05-exr-patch cho thấy tỉ lệ tế bào đã dung hợp có màu trộn hoàn toàn theo thời gian, giống kết quả của Frye và Edidin. Các con số được dựng lên cho bài này.

1. Vào thời điểm nào thì một nửa số tế bào đã trộn hoàn toàn?
2. Đường cong phẳng ở lúc đầu, rồi leo lên, rồi phẳng lại gần 0,95. Vì sao nó không bắt đầu leo ngay?
3. Một đường cong thứ hai, đo trong lạnh, lên chậm hơn nhiều. Hãy đánh dấu nơi bạn sẽ vẽ nó, và nói vì sao lạnh làm chậm sự trộn.
:::

::: figure fig:c1-05-exr-patch {fig=c1-05-exr-patch width=0.65 alt="Một đồ thị với thời gian từ 0 tới 60 phút theo chiều ngang và tỉ lệ tế bào đã trộn hoàn toàn từ 0 tới 1 theo chiều dọc. Một đường cong hình chữ S bắt đầu gần 0, giữ thấp tới khoảng 10 phút, dâng dốc giữa 15 và 35 phút, và phẳng ra gần 0,95 vào phút 50."}
Tỉ lệ tế bào đã dung hợp có màu trộn hoàn toàn theo thời gian, trong @exr:read-the-strip.
:::

::: exercise exr:why-no-edge {level=2 kind=derivation}
Một mảng lớp kép tròn phẳng có bán kính $R$. Vành của nó, nơi các đuôi phơi ra với nước, là một đường tròn có chu vi $2\pi R$. Hai mặt của nó có diện tích $2\pi R^2$.

1. Hãy chứng minh rằng chiều dài vành trên mỗi đơn vị diện tích giảm theo $1/R$.
2. Vậy một mảng muốn lớn hay nhỏ? Việc lớn lên có bao giờ loại bỏ được vành không?
3. Hình dạng nào hoàn toàn không có vành? Hãy dùng điều này để giải thích vì sao một tế bào là một cái túi khép kín và vì sao một màng bị rách tự gắn kín lại.
:::

::: exercise exr:lipid-beats-protein {level=2 kind=computation}
Một lipid có $D = \qty{1}{\micro m^2/s}$ và một protein có $D = \qty{0.01}{\micro m^2/s}$.

1. Trong một khoảng thời gian cố định, khoảng cách trôi được tăng theo căn bậc hai của $D$. Lipid vượt protein một hệ số bao nhiêu?
2. Protein rộng khoảng mười lần lipid. Hãy nói bằng lời vì sao một vật rộng hơn trôi chậm hơn trong cùng một tấm.
3. Protein mất khoảng 40 phút để trải khắp một tế bào. Lipid sẽ mất khoảng bao lâu trên cùng tế bào ấy?
:::

::: exercise exr:plan-the-control {level=2 kind=context}
Frye và Edidin lo rằng các màu trộn lẫn có thể đến từ việc tế bào dựng protein mới khắp bề mặt của nó, chứ không phải từ việc protein cũ trôi. Họ chặn việc tạo protein bằng một loại thuốc và vẫn thấy các màu trộn như thường.

1. Kết quả nào sẽ cho họ biết sự trộn *đúng là* từ protein mới?
2. Họ cũng làm lạnh các tế bào, điều này làm chậm sự trộn. Vì sao điều này chỉ về sự trôi chứ không phải về protein mới?
3. Hãy nêu một điều mà thí nghiệm của họ không thể cho họ biết, mà công trình về sau đã tìm ra.
:::

::: exercise exr:alcohol-leak {level=2 kind=context}
Trong bài thực hành bạn đã phá màng củ dền bằng nhiệt. Một người bạn muốn thử cồn thay vào đó. Hãy lên kế hoạch với bộ dụng cụ của @lab:beet-leak. Hãy nói bạn thay đổi gì, giữ nguyên gì, cần bao nhiêu ống, và nhóm đối chứng của bạn là gì. Hãy nói bạn sẽ thấy gì nếu cồn phá màng, và gì nếu nó không phá.
:::

::: exercise exr:flip-cost {level=3 kind=estimation}
Một lipid thực hiện một bước đi ngang khoảng mười triệu lần mỗi giây nhưng chỉ lật sang mặt kia khoảng một lần mỗi giờ.

1. Một bước đi ngang thường xuyên hơn một lần lật một hệ số bao nhiêu?
2. Tốc độ của một động tác hiếm giảm mạnh khi chi phí năng lượng của nó tăng. Trong một hai câu, hãy nói cú lật phải làm điều gì mà bước đi ngang không phải làm, và vì sao điều đó lại tốn kém đến thế.
3. Một tế bào có thể tạo một protein đặc biệt, một flippase, chở các lipid băng qua. Vì sao một tế bào lại tiêu năng lượng cho một protein như vậy, trong khi sự lật mặt vẫn tự xảy ra?
:::

::: exercise exr:design-a-liposome {level=3 kind=context}
Một công ty dược muốn chở một loại thuốc ưa nước đi trong máu bên trong một cái túi lớp kép tí hon, một liposome, rồi giải phóng nó tại một khối u.

1. Hãy vẽ nơi thuốc ưa nước nằm trong túi, và vì sao nó ở lại đó.
2. Cái túi không được rò hay rã ra trong máu, vốn ấm. Dùng @sec:the-skin-of-the-cell-across-scales, hãy nêu một cách làm cho lớp kép giữ được với nhau ở nhiệt độ cơ thể.
3. Màng của một khối u thường lỏng hơn bình thường. Hãy gợi ý, trong hai câu, cách công ty có thể dùng nhiệt tại khối u để làm cái túi giải phóng thuốc của nó. Ý này được dựng trên thí nghiệm nào của chương này?
:::
