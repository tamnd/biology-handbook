---
title: Bài tập
source: content/F6-programming-for-biologists/11-dice/exercises.md
source_hash: "525b1949"
translator: agent:f6-ch11
reviewed_by: ""
---

Hãy dự đoán trước, rồi mới chạy. Mỗi chương trình có ngẫu nhiên đều in số mầm của nó. Chỗ nào không ghi nguồn thì các con số là bịa ra.

::: exercise exr:f6-11-another-ring {level=1 kind=computation}
Hãy làm bằng giấy và bút chì.

1. Dùng quy tắc ở @sec:a-machine-that-cannot-throw, `(5*number + 3) % 16`, và bắt đầu từ 2. Viết ra bốn số tiếp theo.
2. Bây giờ dùng `(4*number + 3) % 16`, và bắt đầu từ 1. Điều gì xảy ra?
:::

::: exercise exr:f6-11-mean-of-the-die {level=1 kind=context}
Một chương trình gieo xúc xắc 60 000 lần và in số trung bình của các lần gieo. Lần chạy nào cũng cho một số gần 2,5.

1. Với một con xúc xắc cân đối có các mặt từ 1 đến 6, bạn chờ đợi số trung bình nào?
2. Dòng nào của chương trình sai, và sai thế nào?
:::

::: exercise exr:f6-11-two-equal-groups {level=1 kind=context}
Hai nhóm mười cây có thể khác nhau bao nhiêu vì ngẫu nhiên? Một sinh viên cho chương trình tạo một bộ sinh với số mầm 11 và rút mười chiều cao cho nhóm thứ nhất. Với nhóm thứ hai, chương trình tạo một bộ sinh mới với số mầm 11 và rút mười chiều cao theo cùng quy tắc. Hiệu của hai số trung bình là 0,0 trong mọi lần chạy, cả với những số mầm khác. Vì sao? Hãy sửa chương trình bằng lời.
:::

::: exercise exr:f6-11-mix-the-pots {level=1 kind=context compute=true}
Tám chậu cây đậu non mang các số từ 1 đến 8. Bốn chậu sẽ đứng ngoài sáng và bốn chậu trong tối.

1. Viết một chương trình với số mầm 42, in ra chậu nào đi đâu. Dùng `Shuffle`.
2. Vì sao chạy nó với nhiều số mầm, cho đến khi những cây cao hơn được chia "đẹp mắt", là một ý tồi?
:::

::: exercise exr:f6-11-small-test {level=2 kind=computation compute=true}
Một bài kiểm thử cần bao nhiêu hạt đậu để tìm ra lỗi "một phần ba thay vì một phần tư"? Bài kiểm thử cho phép bốn độ lệch chuẩn về mỗi phía của số đếm đúng.

1. Tính các giới hạn cho 80, 800 và 8 000 hạt.
2. Viết một chương trình tạo hạt đậu với xác suất sai $\frac{1}{3}$, làm 1 000 lần cho mỗi con số trong ba con số ấy, và đếm xem lỗi lọt qua bài kiểm thử bao nhiêu lần.
:::

::: exercise exr:f6-11-weldons-patience {level=2 kind=estimation}
Một con xúc xắc ra mặt năm hoặc mặt sáu với xác suất 0,3377 thay vì 0,3333. Bạn phải gieo bao nhiêu con cho đến khi chênh lệch bằng bốn độ lệch chuẩn? Như vậy là bao nhiêu giờ, với mười hai con xúc xắc và mười giây cho mỗi lần gieo?
:::

::: exercise exr:f6-11-median-interval {level=2 kind=data compute=true}
Hãy tính khoảng *bootstrap* 95 phần trăm cho *trung vị* của mười con chim cánh cụt của ta, với 10 000 vòng và số mầm 11.

1. So độ rộng của nó với khoảng của số trung bình.
2. Trung vị của các mẫu rút lại chỉ nhận vài giá trị khác nhau. Vì sao?
:::

::: exercise exr:f6-11-all-27 {level=2 kind=computation compute=true}
Viết một chương trình có ba vòng lặp, cái này nằm trong cái kia, tạo ra cả 27 mẫu rút lại của các chiếc lá 1, 2 và 6, rồi in trung bình và phương sai của 27 số trung bình.

1. Nó có cần số mầm không?
2. Với mười con chim cánh cụt của ta sẽ có bao nhiêu mẫu rút lại?
:::

::: exercise exr:f6-11-sprouted-seeds {level=2 kind=data compute=true}
Trên một khay, 17 trong 20 hạt nảy mầm; trên một khay khác, 20 trong 20. Hãy viết hạt nảy mầm là 1 và hạt kia là 0, để số trung bình chính là tỉ lệ.

1. Tính khoảng *bootstrap* 95 phần trăm của cả hai tỉ lệ, với số mầm 11.
2. Khoảng của khay thứ hai nói gì về hạt tiếp theo? Bạn có tin không?
:::

::: exercise exr:f6-11-read-the-cover {level=2 kind=data}
Hãy nhìn đầu ra của chương trình ở @sec:when-the-bootstrap-fails, với 3 đến 50 con chim.

1. Với mẫu nào thì khoảng trượt khỏi số trung bình thật nhiều nhất, và trượt bao nhiêu lần?
2. Mỗi số phần trăm đến từ 2 000 mẫu. Độ lệch chuẩn của nó là bao nhiêu nếu số phần trăm thật là 95?
3. Khoảng với 50 con chim có kém hơn 95 phần trăm không, hay đó có thể là trò chơi của ngẫu nhiên?
:::

::: exercise exr:f6-11-three-whales {level=2 kind=context}
Một báo cáo viết: "Chúng tôi đã đo ba con cá voi. Một phép bootstrap với một triệu vòng cho chiều dài trung bình của quần thể với độ chính xác cao, từ 12,1 đến 12,9 m. Nó cũng cho chiều dài lớn nhất của loài, 13,0 m." Hãy nêu ba chỗ sai, và viết một câu mà số liệu thật sự ủng hộ.
:::

::: exercise exr:f6-11-with-plant-food {level=3 kind=data compute=true}
Tám cây đậu non được bón phân và tám cây thì không. Chiều cao của chúng, tính bằng mm, sau hai tuần (số bịa ra) là:

có bón: 148, 162, 155, 171, 139, 166, 158, 150

không bón: 141, 150, 137, 159, 146, 152, 133, 144

Viết một chương trình cho ra hiệu của hai số trung bình cùng với khoảng *bootstrap* 95 phần trăm của nó. Bạn rút các mẫu rút lại như thế nào?
:::

::: exercise exr:f6-11-chicks-in-nests {level=3 kind=data compute=true}
Năm cái tổ được rút ngẫu nhiên, và cả bốn chim non của mỗi tổ đều được cân. Khối lượng tính bằng g (số bịa ra) là:

| Tổ | Chim non |
| --- | --- |
| 1 | 410, 415, 405, 412 |
| 2 | 372, 380, 377, 369 |
| 3 | 398, 391, 402, 395 |
| 4 | 440, 436, 447, 441 |
| 5 | 385, 390, 379, 388 |

Hãy tính khoảng *bootstrap* của khối lượng trung bình hai lần. Lần đầu, mỗi vòng rút 20 chim non riêng lẻ; lần sau, mỗi vòng rút 5 tổ nguyên vẹn. Khoảng nào nói thật?
:::

::: exercise exr:f6-11-orders-and-seeds {level=3 kind=derivation}
Bạn chia 25 chậu bằng cách xáo chúng, với số mầm kiểu `uint64`, có 64 chỗ cho một số 0 hoặc một số 1. 25 chậu có thể đứng theo bao nhiêu thứ tự? Mọi thứ tự có ra được từ chương trình này không? Điều đó có quan trọng với thí nghiệm của bạn không?
:::

::: exercise exr:f6-11-middle-square {level=3 kind=computation compute=true}
Quy tắc của von Neumann, bản nhỏ: lấy một số có hai chữ số, bình phương nó, viết kết quả bằng bốn chữ số (thêm số không ở đầu nếu cần), và giữ hai chữ số ở giữa. Vậy 44 cho 1936 rồi 93.

1. Đi tiếp từ 44 bằng tay. Nó kết thúc ở đâu?
2. Bắt đầu từ 24. Điều gì xảy ra?
3. Viết một chương trình thử mọi điểm bắt đầu từ 0 đến 99 và cho biết bao nhiêu trong số đó kết thúc ở 0.
:::
