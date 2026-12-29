---
title: Bài tập
source: content/F7-laboratory-methods/02-controls-for-a-method/exercises.md
source_hash: "9776f62d"
translator: agent:f7-ch02
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số liệu tự đặt thì có ghi rõ.

::: exercise exr:f7-02-name-the-lie {level=1 kind=context}
Với mỗi trường hợp, hãy nêu đối chứng đáng lẽ đã bắt được nó.

1. Các tế bào ấm đã sáng từ trước khi có ai sưởi chúng.
2. Máy ảnh thấy ánh sáng từ tờ màng, và ở đó không có protein nào.
3. Một protein trong sữa không cho enzyme làm việc, và cái ống vẫn tối.
4. Làn này nhận số tế bào gấp đôi làn bên cạnh.
:::

::: exercise exr:f7-02-rounds-behind {level=1 kind=computation}
Trong mỗi vòng chép, số mảnh tăng gấp đôi.

1. Một mảnh lạc cần bao nhiêu vòng để vượt một triệu bản?
2. Một mẫu bắt đầu với 32 mảnh. Nó đi trước một ống có một mảnh bao nhiêu vòng?
3. Một mẫu khác cũng bắt đầu với 1 mảnh. Điều này nói gì về việc tìm những lượng nhỏ nhất?
:::

::: exercise exr:f7-02-three-waters {level=2 kind=computation}
Ở một phòng thí nghiệm tự đặt, cứ năm ống thì một ống có một mảnh lạc, mỗi ống theo sự may rủi của riêng nó.

1. Một ống nước đơn lẻ sạch với xác suất bao nhiêu?
2. Cả bốn ống nước cùng sạch với xác suất bao nhiêu?
3. Bạn cần bao nhiêu ống nước để chất bẩn lộ ra trong ít nhất 95 lần chạy trên 100?
:::

::: exercise exr:f7-02-spike-table {level=1 kind=computation}
Đường trong ba loại nước quả, với số liệu tự đặt. Vào phần thứ hai của mỗi loại, người ta thêm 50 đơn vị.

| Nước quả | Số đọc | Số đọc khi thêm 50 |
| --- | --- | --- |
| táo | 80 | 128 |
| nho | 60 | 90 |
| chanh | 5 | 10 |

Với mỗi loại, hãy tính phần đường thêm vào được tìm lại, và số đọc đã sửa. Với loại nào bạn ít tin giá trị đã sửa nhất?
:::

::: exercise exr:f7-02-price-of-division {level=2 kind=data}
Lấy bảng của @ex:f7-02-loading.

1. Tính trung bình của ba vạch thô của X ở 25 °C và ở 37 °C, và mức tăng.
2. Với 37 °C, lấy giá trị lớn nhất trừ giá trị nhỏ nhất rồi chia cho trung bình. Làm như vậy cho các vạch thô và cho các số đã chia.
3. Mức tăng gần như nhau dù có chia hay không. Điều này nói gì về việc nạp mẫu trong ví dụ này? Phép chia có vô ích không?
:::

::: exercise exr:f7-02-false-rise {level=2 kind=derivation}
Một protein X không hề thay đổi. Đối chứng nạp mẫu giảm còn phần $p$ của giá trị cũ khi tế bào được xử lí.

1. Hãy chỉ ra rằng X chia cho đối chứng nạp mẫu dường như tăng theo hệ số $1/p$.
2. Trong nghiên cứu về tuỷ sống, actin thấp hơn 19,3 phần trăm và tubulin thấp hơn 7,3 phần trăm [@eaton2013]. Mỗi protein cho hệ số giả nào?
3. X thật sự tăng theo hệ số $r$, và đối chứng nạp mẫu theo hệ số $q$. Bạn đọc được gì sau phép chia? Với $q$ nào thì một sự tăng thật trông như không có gì thay đổi?
:::

::: exercise exr:f7-02-rim-of-any-plate {level=2 kind=derivation}
Một đĩa có $r$ hàng và $c$ cột, cả hai ít nhất bằng 2.

1. Hãy chỉ ra rằng $2r + 2c - 4$ giếng của nó nằm ở rìa.
2. Tính tỉ lệ giếng rìa cho các đĩa $4 \times 6$, $8 \times 12$ và $16 \times 24$.
3. Mua đĩa nhiều giếng hơn có giúp chống lại một cái rìa khô không? Hãy nghĩ cả đến các giọt.
:::

::: exercise exr:f7-02-cups-of-mira {level=2 kind=data}
Mira đọc mười cốc nước màu, như trong @lab:f7-02-two-readings. Các con số là tự đặt.

| Lần đọc | Cốc ít màu | Cốc nhiều màu |
| --- | --- | --- |
| tên bị giấu | 4, 5, 5, 4, 5 | 6, 5, 6, 5, 6 |
| tên ở trước mắt | 4, 4, 5, 4, 4 | 7, 7, 6, 7, 7 |

1. Tính bốn trung bình và hai khoảng cách.
2. Sự biết đã thêm vào bao nhiêu?
3. Mira đọc các cốc giấu tên trước. Khoảng cách lớn hơn còn có thể có lí do nào khác, và bạn thử nó thế nào?
:::

::: exercise exr:f7-02-a-day-of-forgetting {level=2 kind=estimation}
Một nhóm tự đặt chạy 12 bản gel mỗi tuần, mỗi bản 15 làn, và làm việc 45 tuần một năm. Một làn tốn khoảng 10 phút công.

1. Ước lượng số giờ mỗi năm dành cho thêm một làn đối chứng trên mỗi bản gel.
2. Một lần chạy không đọc được tốn ba ngày, mỗi ngày 8 giờ. Mỗi năm làn ấy phải ngăn được bao nhiêu lần chạy hỏng thì mới đáng công?
3. Phép tính này còn thiếu khoản nào?
:::

::: exercise exr:f7-02-read-the-abstract {level=2 kind=context}
Một bản tóm tắt tự đặt viết: "Cây nhận dịch chiết E cao hơn cây không xử lí 20 phần trăm (mỗi bên 12 chậu). Dịch chiết được hoà trong cồn loãng. Các chậu có dịch chiết đứng trên bàn bên cửa sổ, và các chậu kia trên bàn bên cạnh. Tác giả thứ nhất đo chiều cao."

Hãy nêu bốn nghi ngờ. Với mỗi nghi ngờ, hãy cho biết đối chứng hay thay đổi trong kế hoạch có thể gỡ nó.
:::

::: exercise exr:f7-02-another-claim {level=2 kind=context}
Hãy dùng tám làn của @fig:f7-02-eight-lanes. Mỗi tuyên bố sau cần những làn nào?

1. "Trong nấm men, ở 102 kDa, kháng thể không thấy gì ngoài X."
2. "Nấm men đã có một ít X ở 25 °C."
3. "Chủng không có gene lại làm được X sau khi gene được trả lại."
4. "Hai lần nạp từ cùng một ống cho cùng một vạch."
:::

::: exercise exr:f7-02-lot-with-a-die {level=2 kind=computation}
Bạn có bốn đối chứng và rút thăm chỗ cho chúng trong 96 giếng của một đĩa, trong đó 36 giếng nằm ở rìa.

1. Tính xác suất để cả bốn nằm ở rìa. (Cái thứ nhất có 36 trong 96 giếng để rơi vào, cái thứ hai 35 trong 95, và cứ thế.)
2. Trong 100 đĩa, chuyện này xảy ra bao nhiêu lần?
3. Hãy lập một cách đặt mà ở đó chuyện này không bao giờ xảy ra, và vẫn là rút thăm.
:::

::: exercise exr:f7-02-n-ray-plan {level=3 kind=context}
Có người bảo bạn rằng họ dùng tay cảm thấy được dưới tấm vải có một thỏi nam châm nhà bếp hay không. Hãy lập một phép thử thuyết phục được cả hai người. Viết một trang. Cái gì được giấu, và giấu ai? Ai giữ danh sách? Thứ tự được rút thế nào? Bạn thử bao nhiêu lần, và cả hai cùng coi bao nhiêu câu trả lời đúng là một dấu hiệu? Hãy chốt điều đó trước khi bắt đầu. Rồi làm cùng một người bạn và báo cáo mọi lần thử.
:::

::: exercise exr:f7-02-figure-in-the-wild {level=3 kind=context}
Hãy tìm một bài báo mở có bản thấm của một protein nấm men, của một loài cây hay của giun tròn. Chọn một hình. Lập một bảng, mỗi làn một hàng: trong làn có gì, nó phải làm gì, và nó gỡ nghi ngờ nào. Rồi trả lời bằng năm câu: cái gì được đo, đối chứng nào có mặt, đối chứng nào thiếu, điều gì vẫn chưa bị loại trừ, và bạn sẽ hỏi các tác giả điều gì.
:::

::: exercise exr:f7-02-program-the-plate {level=3 kind=computation}
Hãy viết một chương trình nhỏ cho đĩa của @ex:f7-02-plate-edge. Giếng rìa đọc 1,11 và giếng trong đọc 1,00, và không có hiệu ứng nào.

1. Rút thăm chỗ cho 16 đối chứng trong 96 giếng và tính trung bình của đối chứng trừ trung bình của mẫu. Làm 10 000 lần.
2. Trung bình của các hiệu là bao nhiêu, và chúng tản ra xa đến đâu?
3. Giờ hãy rút thăm bên trong phần rìa và bên trong phần giữa, với 6 đối chứng ở rìa và 10 ở trong. Độ tản ra sao?
4. Hãy nói bằng hai câu rút thăm làm được gì, và các khối thêm vào điều gì.
:::
