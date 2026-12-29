---
title: Bài tập
source: content/F5-mathematical-models-in-biology/15-criticism/exercises.md
source_hash: "31abfb55"
translator: agent:f5-ch15
reviewed_by: ""
---

"Ba quy tắc" là @eq:f5-15-timer, @eq:f5-15-sizer và @eq:f5-15-adder. Ở 37 °C hãy lấy $c = 2.155$, $S = 4.55$ µm, $\Delta = 2.44$ µm và $f = 0.464$. Trước khi tính, hãy nói bằng lời bạn chờ đợi điều gì.

::: exercise exr:f5-15-duckweed-residuals {level=1 kind=computation}
Bèo tấm phủ 10, 13, 17, 22 và 29 đêximét vuông của một cái chậu vào các ngày 0 đến 4. (Các con số là bịa ra.) Đường bình phương tối thiểu là: diện tích $= 8.8 + 4.7 \times$ ngày.

1. Tìm năm phần dư và vẽ chúng theo ngày.
2. Bạn thấy hình dạng nào trong bốn hình dạng, và nó nói gì về sự tăng trưởng theo đường thẳng?
:::

::: exercise exr:f5-15-could-it-fail {level=1 kind=context}
Trong các sự ăn khớp sau, cái nào là phép thử, và cái nào không thể trượt?

1. Đường bình phương tối thiểu có cùng trung bình với dữ liệu.
2. Một mô hình đồng hồ khớp ở 37 °C cho đúng chiều dài trung bình lúc phân chia ở 37 °C.
3. Quy tắc cộng thêm, khớp với hai số trung bình, cho đúng đường trở về của những tế bào sinh ra quá dài.
4. Một quy tắc có năm tham số đi qua năm điểm đo.
:::

::: exercise exr:f5-15-short-birth {level=1 kind=computation}
Một tế bào ở 37 °C sinh ra dài 1,50 µm. Hãy tìm chiều dài của nó lúc phân chia và chiều dài lúc mới sinh của tế bào con được theo dõi, theo từng quy tắc trong ba quy tắc.
:::

::: exercise exr:f5-15-match-the-repair {level=1 kind=context}
Bốn đồ thị phần dư cho thấy (a) một cái quạt, (b) một cái bát, (c) một dải nằm ngang, và (d) các dấu là cộng suốt cả buổi sáng và là trừ suốt cả buổi chiều. Với mỗi đồ thị, hãy chọn việc nên làm trước: đổi độ cong của đường cong; xem lại dụng cụ và căn phòng; cho các giá trị lớn trọng số nhỏ hơn; tìm một phép thử loại khác.
:::

::: exercise exr:f5-15-day-of-cover {level=1 kind=computation}
Bèo tấm lớn theo quy tắc hàm mũ. Ngày mà cái ao bị phủ kín là $t = \ln(A/A_0)/r$, với $A = 1000$ m² là diện tích của ao, $A_0 = 1$ m² là diện tích vào ngày 0, và $r = 0.20$ mỗi ngày.

1. Tìm ngày đó.
2. Tăng $r$ thêm 1 phần trăm, rồi tăng $A_0$ thêm 1 phần trăm, và mỗi lần tìm lại ngày đó.
3. Cho biết hai độ nhạy. Con số nào nên được đo cẩn thận hơn?
:::

::: exercise exr:f5-15-colder-rods {level=2 kind=data}
Ở 27 °C, quy tắc đồng hồ tốt nhất có $c = 2.170$ và quy tắc cộng thêm tốt nhất có $\Delta = 1.994$ µm. Năm trong mười nhóm là:

| Nhóm | 1 | 3 | 5 | 8 | 10 |
| --- | --- | --- | --- | --- | --- |
| Mới sinh (µm) | 1,31 | 1,52 | 1,62 | 1,82 | 2,43 |
| Phân chia (µm) | 3,34 | 3,51 | 3,64 | 3,76 | 4,47 |

1. Tìm phần dư của cả hai quy tắc.
2. So sánh chúng với phần dư ở 37 °C. Phán quyết có còn đứng vững không?
:::

::: exercise exr:f5-15-one-family {level=2 kind=derivation}
Cả ba quy tắc đều là trường hợp riêng của một đường thẳng: $L_d = a L_b + b$.

1. Cho biết $a$ và $b$ của quy tắc đồng hồ, thước đo và cộng thêm.
2. Tế bào con được theo dõi nhận phần $f$. Tìm điểm bất động của chiều dài lúc mới sinh và hệ số làm co khoảng lệch trong một thế hệ.
3. Với $a$ nào thì chiều dài được giữ đứng yên? Điều này nói gì về quy tắc đồng hồ?
4. Độ dốc đo được ở 37 °C là $a = 0.93$. Khoảng lệch co lại theo hệ số nào, và so với quy tắc cộng thêm thì sao?
:::

::: exercise exr:f5-15-outline {level=2 kind=derivation}
Đường viền quanh mỗi tế bào cộng thêm một đoạn không đổi $m$ vào mỗi chiều dài đo được.

1. Các chiều dài thật tuân theo quy tắc cộng thêm. Chứng tỏ rằng các chiều dài đo được cũng tuân theo nó, với cùng $\Delta$.
2. Các chiều dài thật tuân theo quy tắc đồng hồ với hệ số $c$. Các chiều dài đo được nằm trên đường thẳng nào?
3. Một hằng số như thế có thể biến một chiếc đồng hồ thật thành độ dốc đo được 0,93 không?
:::

::: exercise exr:f5-15-how-many-rods {level=2 kind=estimation}
Bạn muốn phân biệt quy tắc cộng thêm với quy tắc thước đo bằng con của những tế bào sinh ra dài 3,33 µm. Từng tế bào con riêng lẻ phân tán với độ lệch chuẩn khoảng 0,67 µm.

1. Dự báo của hai quy tắc cho đời con đầu tiên cách nhau bao xa?
2. Trung bình của $n$ tế bào con phân tán $0.67/\sqrt{n}$ µm. Bạn cần bao nhiêu tế bào con để khoảng cách bằng bốn lần độ phân tán này?
3. Cần bao nhiêu để thấy, theo cùng cách ấy, một khoảng cách 0,05 µm, tức khoảng cách giữa quy tắc cộng thêm và số trung bình đo được?
:::

::: exercise exr:f5-15-lakes {level=2 kind=context}
Một mô hình cho chiều dài của cá từ tuổi của nó. Nó được khớp với 500 con cá từ năm hồ, mỗi hồ 100 con. Các tác giả rút thăm để riêng 50 con, và mô hình làm tốt trên những con này. Họ viết: "Mô hình đúng cho các hồ."

1. Phép thử của họ cho thấy điều gì?
2. Bạn sẽ chia cũng 500 con cá ấy thế nào để thử câu trên?
3. Vì sao mức sai trong phép thử của bạn có lẽ sẽ lớn hơn, và vì sao đó là mức sai trung thực?
:::

::: exercise exr:f5-15-nine-cells {level=2 kind=computation}
Chín tế bào bịa ra tuân theo quy tắc cộng thêm với trung bình 2,4 µm. Có ba chiều dài lúc mới sinh, 1,7, 2,1 và 2,5 µm, và mỗi chiều dài đi với từng đoạn dài thêm trong ba đoạn 1,8, 2,4 và 3,0 µm.

1. Viết ra chín chiều dài lúc phân chia.
2. Xếp các tế bào theo chiều dài lúc mới sinh thành ba nhóm, mỗi nhóm ba tế bào. Tìm đoạn dài thêm trung bình của mỗi nhóm.
3. Xếp chúng theo chiều dài lúc phân chia thành ba nhóm, mỗi nhóm ba tế bào. Lại tìm đoạn dài thêm trung bình. Cái gì đã sai?
:::

::: exercise exr:f5-15-tub-slows-down {level=2 kind=context}
Bèo tấm trong một cái chậu lớn chậm lại sau hai tuần. Một người nói rằng các cây che bóng và chen lấn nhau. Người khác nói rằng chất dinh dưỡng trong nước đã hết.

1. Cả hai ý đều khớp với cùng một đường cong. Hãy liệt kê ba thứ bạn có thể thay đổi hoặc đo, và điền vào một bảng xem mỗi ý nói trước điều gì.
2. Bạn sẽ chọn dòng nào, và đối chứng là gì?
3. Kết quả nào sẽ bác bỏ từng ý? Kết quả nào không bác bỏ ý nào?
:::

::: exercise exr:f5-15-steady-spread {level=3 kind=derivation}
Trong quy tắc cộng thêm có ngẫu nhiên, $L_b(n+1) = f\,(L_b(n) + \Delta)$ cộng một sai số ngẫu nhiên có trung bình 0 và phương sai $v$. Sai số không phụ thuộc vào chiều dài lúc mới sinh.

1. Chứng tỏ rằng phương sai của chiều dài lúc mới sinh lắng xuống ở $v/(1 - f^2)$. (Với các sai số độc lập, phương sai cộng lại, và phương sai của $f$ nhân một số bằng $f^2$ nhân phương sai của số ấy.)
2. Sai số đo được của lần sinh sau có độ lệch chuẩn 0,335 µm ở 37 °C. Quy tắc cộng thêm cho độ lệch chuẩn nào của chiều dài lúc mới sinh? Độ lệch chuẩn đo được là 0,382 µm.
3. Vì sao cùng phép tính ấy không cho câu trả lời nào với quy tắc đồng hồ?
:::

::: exercise exr:f5-15-run-the-rules {level=3 kind=computation}
Hãy dùng một bảng tính. Cho 100 dòng bắt đầu ở 2,11 µm. Ở mỗi thế hệ, rút một sai số ngẫu nhiên cho chiều dài lúc phân chia, với trung bình 0 và độ lệch chuẩn 0,6 µm cho quy tắc cộng thêm. Với quy tắc đồng hồ, hãy nhân với $e^{x}$, trong đó $x$ là một số ngẫu nhiên có trung bình 0 và độ lệch chuẩn 0,157. Chạy 70 thế hệ.

1. Vẽ chiều dài ngắn nhất và dài nhất lúc mới sinh của mỗi thế hệ cho cả hai quy tắc.
2. So sánh với khoảng đo được ở thế hệ 69, từ 1,49 đến 3,70 µm.
3. Vài dòng của quy tắc đồng hồ kết thúc ở rất xa bên ngoài. Một lần chạy như thế có đủ để bác bỏ quy tắc đồng hồ không?
:::

::: exercise exr:f5-15-swinging-store {level=3 kind=derivation}
Trong một tế bào có kho phân chia, đoạn dài thêm luân phiên nhau: $\Delta_1$ ở một thế hệ, $\Delta_2$ ở thế hệ sau, và cứ thế. Tế bào con nhận một nửa chiều dài.

1. Tìm hai chiều dài lúc mới sinh mà dòng tế bào lắng vào và đi qua đi lại giữa chúng.
2. Đặt $\Delta_1 = 2.2$ µm và $\Delta_2 = 1.8$ µm. Khi đoạn dài thêm dao động 10 phần trăm, chiều dài lúc mới sinh dao động bao nhiêu phần trăm quanh trung bình của nó?
3. Vì sao thí nghiệm của @ev:f5-15-swinging-supply dùng một dao động chậm hơn, với chu kì khoảng bốn thế hệ?
:::
