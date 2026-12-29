---
title: Những con dế báo nhiệt độ
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/05-crickets-that-tell-the-temperature.md
source_hash: "cb1735b5"
translator: agent:f5-ch01
reviewed_by: ""
---

Một buổi tối ấm, một cái cây trong vườn, và đâu đó trong đám lá có một con dế cây. Bạn sẽ không tìm thấy nó, nhưng bạn đếm được tiếng kêu của nó. Vào một tối mát, nó kêu nhanh hơn tiếng tích tắc của đồng hồ một chút. Vào một tối nóng, nó kêu nhanh đến mức bạn đếm không kịp.

Năm 1897, nhà vật lí Amos Dolbear biến điều đó thành một quy tắc. Ông cho số tiếng kêu mỗi phút ở vài nhiệt độ, và biết số này thì tìm được số kia [@dolbear1897]. Gọi $C$ là số tiếng kêu mỗi phút và $T$ là nhiệt độ không khí theo độ Celsius, các con số của ông nói

$$ C = 40 + 7.2 \,(T - 10). $$

Bốn mươi tiếng kêu mỗi phút ở 10 độ, và thêm 7,2 tiếng cho mỗi độ cao hơn. Dolbear dùng độ Fahrenheit, và ở đó mỗi độ thêm 4 tiếng kêu.

Đây là một mô hình toán học không có ô nào cả. Không có gì chảy. Hai đại lượng được buộc vào nhau bằng một đường thẳng, và đường thẳng ấy có hai tham số, 40 và 7,2.

## Mô tả

Trước hết, quy tắc này *mô tả*. Nó gói nhiều số đếm vào hai con số mà bạn viết được lên một tấm thẻ. Một bản mô tả nói mọi thứ đã ra sao. Nó không hứa gì về ngày mai, hay về một khu vườn khác.

## Dự đoán

Bây giờ hãy đòi nhiều hơn. Tối nay bạn đếm được 100 tiếng kêu trong một phút. Trời ấm chừng nào? Hãy lật ngược quy tắc:

$$ T = 10 + \frac{100 - 40}{7.2} = 18.3. $$

"Trời đang 18 độ" là một *dự đoán*: một câu nói về điều bạn chưa nhìn tới. Rồi bạn đi lấy nhiệt kế. Một dự đoán có thể sai, nên nó đáng giá hơn một bản mô tả.

Carl và Edward Bessey đếm tiếng dế cây ở Lincoln, bang Nebraska, vào mùa hè năm 1897, và đến mùa thu họ đọc bài ngắn của Dolbear [@bessey1898].

::: evidence ev:f5-01-crickets (Quy tắc có đúng ở một khu vườn khác không?)
*Câu hỏi.* Tiếng kêu có đi theo nhiệt độ không, và quy tắc của Dolbear có đúng ở một nơi khác không?

*Phương pháp.* Hai người nhà Bessey theo dõi tám con dế, mỗi con ở một cái cây riêng, từ vài ngày đến ba tuần. Họ đếm tiếng kêu và đọc nhiệt kế, tất cả 86 lần [@bessey1898].

*Đối chứng.* Vào một tối mát, họ mang một con dế vào một căn phòng ấm. Giờ giấc và mùa vẫn y như thế.

*Kết quả.* Sau vài phút, con dế này kêu nhanh gần gấp đôi những con ở ngoài, gần với nhịp của những tối khác ấm bằng căn phòng. Ngoài trời, các số đếm nằm gần một đường thẳng. Đó không phải là đường của Dolbear: ở 19,2 độ, bốn con dế cho 122, 121, 122 và 118 tiếng kêu, còn quy tắc của ông nói 106.

*Loại trừ.* Giờ trong ngày hay ngày tháng không quyết định nhịp kêu, vì con dế trong phòng không giữ nhịp của những con ở ngoài.

*Còn bỏ ngỏ.* Dolbear không nêu tên loài dế. Khác biệt do loài dế, do nơi chốn hay do cách đếm thì các bài báo không nói.
:::

@fig:f5-01-crickets cho thấy dự đoán sai ra sao. Mọi chấm đều nằm trên đường của Dolbear. Vậy mà chúng vẫn nằm gần *một* đường thẳng. Hai người nhà Bessey cũng đưa ra đường ấy, và theo đơn vị của chúng ta nó vào khoảng

$$ C = 45 + 8.5 \,(T - 10). $$

::: figure fig:f5-01-crickets {fig=f5-01-crickets width=1 alt="Số tiếng kêu mỗi phút từ 0 đến 220 theo nhiệt độ không khí từ 10 đến 30 độ Celsius. 52 chấm tăng từ 81 tiếng kêu ở 12,5 độ lên khoảng 195 ở 28 độ, với một chấm ở 207. Một đường liền tên là Dolbear, 1897 chạy bên dưới mọi chấm. Một đường đứt nét tên là Bessey, 1898 chạy qua giữa các chấm, nhưng dưới 16 độ thì phần lớn các chấm nằm trên nó."}
Dế cây ở Lincoln, bang Nebraska, năm 1897. Mỗi chấm là một hay vài lần đếm, đọc từ đồ thị mà hai người nhà Bessey đã in [@bessey1898], nên nó có thể lệch một hai tiếng kêu. Đường liền là quy tắc của Dolbear [@dolbear1897], và đường đứt nét là quy tắc của nhà Bessey.
:::

*Dạng* của mô hình đi được từ khu vườn này sang khu vườn kia, còn *các tham số* thì không. Điều này thường gặp trong sinh học: kiểu quy tắc thì đúng ở nhiều nơi, và các con số của nó phải được đo lại cho mỗi nơi và mỗi loài.

Dưới khoảng 16 độ, phần lớn các chấm nằm trên cả đường của chính họ. Hai người nhà Bessey đã thấy điều ấy và viết rằng một đường cong sẽ hợp hơn. Và ở xa ngoài vùng có chấm thì quy tắc nói nhảm.

::: example ex:f5-01-frozen-cricket (Hỏi quy tắc ở chỗ chưa ai đếm)
Hãy đưa một đêm lạnh 4 độ vào quy tắc của Dolbear:
$$ C = 40 + 7.2 \times (4 - 10) = -3.2. $$
Một con dế không thể kêu âm ba tiếng. Quy tắc về đến số không ở khoảng 4,4 độ, vì $10 - 40/7.2 = 4.4$. Lỗi không phải ở quy tắc, vì chưa ai hỏi dế ở nhiệt độ ấy. Lỗi là dùng nó ở ngoài khoảng dữ liệu của nó.
:::

## Điều nó không làm

Hãy hỏi đường thẳng ấy vì sao dế kêu nhanh hơn khi trời ấm. Đường thẳng im lặng. Trong nó không có cơ, không có dây thần kinh và không có cánh.

Vậy một mô hình có thể dự đoán tốt mà không giải thích được gì. Bảng thuỷ triều cũng thuộc loại này, với những cột giờ dài luôn ứng nghiệm mà không một lời về Mặt Trăng. Điều ngược lại có thể có không: một mô hình giải thích được, dù không ai dám đánh cuộc vào các con số của nó?

::: check chk:f5-01-a-count-at-night
Bạn đếm được 90 tiếng kêu trong một phút. Hãy tính nhiệt độ theo quy tắc của Dolbear và theo quy tắc của nhà Bessey. Chúng khác nhau bao nhiêu? Bạn sẽ làm gì trước khi tin một trong hai quy tắc ở khu vườn của mình?
:::
