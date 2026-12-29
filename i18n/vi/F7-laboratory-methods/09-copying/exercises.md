---
title: Bài tập
source: content/F7-laboratory-methods/09-copying/exercises.md
source_hash: "7ac5d4ed"
translator: agent:f7-ch09
reviewed_by: ""
---

Mọi số liệu trong các bài tập là số đặt ra, trừ khi có một nguồn đứng bên cạnh.

::: exercise exr:f7-09-six-rounds {level=1 kind=computation}
Bạn bắt đầu với một mảnh mạch kép, và mỗi mạch được chép trong mỗi vòng.

1. Sau 6 vòng có bao nhiêu mảnh?
2. Bao nhiêu mảnh trong đó có độ dài đúng ở cả hai mạch?
3. Sau vòng nào thì hơn chín phần mười số mảnh là đúng?
:::

::: exercise exr:f7-09-twenty-five {level=1 kind=computation}
Một ống bắt đầu với 40 phân tử. Dùng $p = 0.9$.

1. Trung bình có bao nhiêu phân tử sau 25 vòng?
2. Với $p = 1$ thì có bao nhiêu?
:::

::: exercise exr:f7-09-address-in-yeast {level=1 kind=estimation}
Hệ gene của nấm men làm bánh có 12 triệu cặp base. Hãy coi các chữ như được rút thăm.

1. Trên cả hai mạch có bao nhiêu chỗ mà một từ có thể bắt đầu?
2. Một từ 12 chữ cho trước tình cờ đứng ở bao nhiêu chỗ?
3. Còn một từ 18 chữ?
:::

::: exercise exr:f7-09-slope {level=2 kind=data}
Một dãy pha loãng mười lần cho các chu kì định lượng sau.

| Số phân tử lúc đầu | $C_q$ |
| --- | --- |
| 1 000 000 | 16,1 |
| 100 000 | 19,6 |
| 10 000 | 23,1 |
| 1 000 | 26,6 |

1. Độ dốc cho mỗi thừa số mười là bao nhiêu?
2. $p$ lớn bao nhiêu?
3. Một ống chưa biết cho 21,0. Nó đã chứa bao nhiêu phân tử?
4. Một ống khác cho 33,0. Bạn viết gì vào bảng?
:::

::: exercise exr:f7-09-correct-the-load {level=2 kind=data}
Lá của một loài cây được giữ ngoài sáng hoặc trong tối. Mỗi loại dùng ba cây.

| | Ngoài sáng | Trong tối |
| --- | --- | --- |
| $C_q$ của một thông điệp, trung bình | 22,4 | 25,9 |
| $C_q$ của một thông điệp không đổi, trung bình | 18,2 | 18,7 |

1. Hai giá trị làm mốc khác nhau bao nhiêu chu kì, và điều này nói gì về RNA?
2. Hãy hiệu chỉnh theo đó. Với $p = 1$, ngoài sáng có gấp bao nhiêu lần thông điệp ấy?
3. Bạn còn đòi xem gì nữa?
:::

::: exercise exr:f7-09-derive-slope {level=2 kind=derivation}
Mọi ống của một đợt chạy cắt ngưỡng khi chúng chứa $T$ phân tử.

1. Hãy chứng tỏ rằng một ống có $N$ phân tử lúc đầu cắt ngưỡng tại $C_q = \log_{10}(T/N)/\log_{10}(1+p)$.
2. Hãy chứng tỏ rằng $C_q$ nằm trên một đường thẳng khi vẽ theo $\log_{10} N$, và tìm độ dốc.
3. Có người đặt ngưỡng cao gấp đôi. Chuyện gì xảy ra với độ dốc, và với $C_q$ của mỗi ống?
:::

::: exercise exr:f7-09-dark-tubes {level=2 kind=computation}
Trong một phép PCR kĩ thuật số, 4 000 trên 20 000 giọt vẫn tối.

1. Số phân tử trung bình trong một giọt là bao nhiêu?
2. Trong tất cả các giọt có bao nhiêu phân tử?
3. Có bao nhiêu giọt sáng, và con số ấy nhỏ hơn thực tế bao nhiêu lần?
:::

::: exercise exr:f7-09-all-bright {level=2 kind=estimation}
Giả sử một mẫu đem đến trung bình 12 phân tử cho mỗi giọt, và có 20 000 giọt.

1. Bạn chờ đợi bao nhiêu giọt tối?
2. Sau đợt chạy bạn nói được gì về mẫu?
3. Bạn sẽ pha loãng nó bao nhiêu lần để khoảng một phần ba số giọt vẫn tối?
:::

::: exercise exr:f7-09-sixteenth {level=2 kind=derivation}
Bạn chơi các tấm thẻ của @lab:f7-09-cards-and-die từ một thẻ, với $p = 0.5$.

1. Xác suất để sau hai vòng có 1, 2, 3 hay 4 thẻ là bao nhiêu?
2. Hãy tính trung bình từ các xác suất ấy và so nó với mệnh đề.
:::

::: exercise exr:f7-09-read-a-gel {level=2 kind=context}
Một bản gel có các làn sau: thang; ống không có lá đi trọn con đường: không có vạch; nước ở bước sao chép: một vạch ở 550 cặp base. Rau chân vịt đã biết và các mẫu trà 1, 2 và 3: mỗi làn một vạch ở 550.

1. Làn nước nói gì?
2. Mẫu trắng của trọn con đường không có vạch. Sao lại thế được, nếu cái chai bị bẩn?
3. Bạn dùng được những làn nào?
:::

::: exercise exr:f7-09-frog-tubes {level=2 kind=estimation}
Ở một cái ao có ít ếch bò, 2 trên 9 ống cho bản sao [@ficetola2008]. Hãy lấy xác suất để một ống cho bản sao là 2/9.

1. Xác suất để một ống đơn lẻ không cho gì, dù ếch có ở đó, là bao nhiêu?
2. Xác suất để cả chín ống đều không cho gì là bao nhiêu?
3. Điều gì suy ra cho một bản báo cáo viết "một mẫu, không có ếch bò"?
:::

::: exercise exr:f7-09-slips-in-a-clone {level=2 kind=computation}
Bạn sao chép một gene 1 500 chữ qua 25 lần nhân đôi.

1. Với Taq, sai $1.5 \times 10^{-4}$ cho mỗi chữ và mỗi lần nhân đôi [@potapov2017], một bản sao trung bình có bao nhiêu chỗ sai?
2. Còn với một enzyme sai $5.3 \times 10^{-7}$ lần?
3. Hãy coi các chỗ sai rơi một cách ngẫu nhiên. Trong mỗi trường hợp, tỉ lệ các bản sao không có chỗ sai nào là bao nhiêu? Dùng quy tắc các giếng trống.
:::

::: exercise exr:f7-09-judge-the-news {level=2 kind=context}
Một tờ báo viết: "Các nhà khoa học tìm thấy DNA của một động vật trong đá 60 triệu năm tuổi. Trình tự ấy không có trong ngân hàng dữ liệu nào, vậy nó không thể là thứ bẩn."

1. Điều này lặp lại trường hợp nào của chương?
2. Vì sao câu thứ hai không phải là một lí do tốt?
3. Hãy nêu ba thứ bạn sẽ tìm trong bài báo.
:::

::: exercise exr:f7-09-find-the-controls {level=3 kind=context}
Lấy một bài báo đọc tự do về cây, nấm men hay động vật hoang dã có dùng PCR.

1. Hãy nói cái gì đã được sao chép và các bản sao nhằm cho thấy điều gì.
2. Lập danh sách các mẫu trắng và các mẫu đã biết. Mẫu nào trong đó đã đi trọn con đường?
3. Nêu một mối ngờ mà không đối chứng nào của bài báo gỡ được, và đối chứng có thể gỡ nó.
:::

::: exercise exr:f7-09-two-in-one {level=3 kind=derivation}
Trong một phép PCR kĩ thuật số có $m$ phân tử cho mỗi giọt, tỉ lệ các giọt không chứa phân tử nào là $e^{-m}$ và tỉ lệ các giọt chứa đúng một phân tử là $m e^{-m}$.

1. Hãy giải thích công thức thứ hai: bắt đầu từ $N$ phân tử và $w$ giếng.
2. Trong các giọt *sáng*, tỉ lệ các giọt chứa hơn một phân tử là bao nhiêu, với $m = 0.1$ và với $m = 1$?
3. Giả sử bạn phá các giọt ra và làm việc với từng phân tử một. Bạn sẽ khuyên dùng $m$ nào, và cái giá là gì?
:::
