---
title: Chạy bốn phương trình
source: content/F5-mathematical-models-in-biology/11-the-spike/05-running-the-four-equations.md
source_hash: "f8cfb682"
translator: agent:f5-ch11
reviewed_by: ""
---

Một mảnh dây thần kinh trong nước biển lạnh nhận một cú đẩy ngắn. Một điện cực đưa điện tích lên lớp màng, và bên trong tăng 15 mV. Rồi bạn buông tay. Bây giờ không có kẹp nào giữ điện thế, và cái vòng mà ta đã cắt ở @sec:holding-the-voltage-still lại khép kín. Điều gì xảy ra?

::: model mod:f5-11-spike (Bốn phương trình của xung thần kinh) {lean="none: an empirical model of one patch of the squid axon"}
*Giả định.* Mảnh màng có cùng một điện thế ở mọi nơi. Nồng độ các ion không đổi trong một xung. Các cổng cùng loại thì như nhau và độc lập, và các tốc độ của chúng chỉ phụ thuộc vào điện thế.

*Phương trình.* Điện thế tuân theo
$$ C\,\frac{dV}{dt} = I_\mathrm{s} - \bar g_\mathrm{Na}\,m^3h\,(V - E_\mathrm{Na}) - \bar g_\mathrm{K}\,n^4\,(V - E_\mathrm{K}) - \bar g_\mathrm{L}\,(V - E_\mathrm{L}), $$ {#eq:f5-11-model}
và mỗi cổng trong ba cổng tuân theo một bản riêng của @eq:f5-11-gate, với $\alpha$ và $\beta$ riêng lấy từ @sec:the-gates-of-the-spike.

*Chỗ mô hình thất bại.* Nó mô tả sợi trục khổng lồ của mực ở gần nhiệt độ của các phép kẹp. Nó không nói gì về cái bơm, về những khoảng thời gian dài, hay về một dây thần kinh có các kênh khác.
:::

Trạng thái của dây thần kinh là bốn con số $V$, $m$, $h$ và $n$. Chúng là các [[state-variable|biến trạng thái]] của nó. Các chữ $\bar g$ có gạch trên là những độ dẫn lớn nhất trong @tbl:f5-11-constants.

## Tự quay tay quay

Đọc trạng thái, tính các thay đổi, đi một bước nhỏ, ghi lại trạng thái mới. Lúc đầu $V = 15$ mV và các cổng vẫn còn ở mức nghỉ.

| Thời gian, ms | $V$, mV | $m$ | $h$ | $n$ | Sodium | Potassium | Kênh rò | Thay đổi của $V$ trong 0,05 ms |
|---|---|---|---|---|---|---|---|---|
| 0,00 | 15,00 | 0,053 | 0,596 | 0,318 | -1,1 | 9,9 | 1,3 | -0,51 |
| 0,05 | 14,49 | 0,076 | 0,591 | 0,321 | -3,1 | 10,1 | 1,2 | -0,41 |
| 0,10 | 14,08 | 0,095 | 0,587 | 0,323 | -6,1 | 10,3 | 1,0 | -0,26 |
| 0,15 | 13,83 | 0,112 | 0,583 | 0,326 | -9,8 | 10,5 | 1,0 | -0,08 |
| 0,20 | 13,75 | 0,125 | 0,578 | 0,328 | -13,8 | 10,7 | 0,9 | +0,11 |

Ba dòng điện tính bằng micrôampe trên mỗi xăng-ti-mét vuông, đi ra là dương. Hãy làm hàng thứ nhất. Tổng là $-1.1 + 9.9 + 1.3 = 10.1$ đi ra. Với $C = 1$, điện thế giảm 10,1 mV mỗi mili giây, tức là 0,51 mV trong 0,05 ms.

Bây giờ hãy đọc dọc các cột. Lúc đầu điện thế *giảm*. Nhưng $m$ đã tăng hơn gấp đôi trong một phần năm mili giây, mà cửa cần ba cổng như thế, nên dòng sodium lớn gấp mười hai lần. Ở hàng thứ năm nó thắng hai dòng kia. Từ đây điện thế tăng, và thêm nhiều cổng $m$ mở ra.

Cứ tiếp tục như vậy 400 dòng thì bạn có xung. Một chương trình làm việc đó trong chớp mắt, và đây là kết quả của nó.

| Thời gian, ms | $V$, mV | $m$ | $h$ | $n$ | $g_\mathrm{Na}$, mS/cm² | $g_\mathrm{K}$, mS/cm² |
|---|---|---|---|---|---|---|
| 0,5 | 17,8 | 0,19 | 0,55 | 0,34 | 0,5 | 0,5 |
| 1,0 | 88,3 | 0,68 | 0,41 | 0,43 | 15,5 | 1,2 |
| 1,25 | 104,1 | 0,95 | 0,32 | 0,54 | 33,2 | 3,1 |
| 2,0 | 69,9 | 0,99 | 0,15 | 0,73 | 17,7 | 10,2 |
| 4,0 | -11,2 | 0,02 | 0,15 | 0,69 | 0,0 | 8,1 |
| 10,0 | -6,2 | 0,02 | 0,52 | 0,37 | 0,0 | 0,7 |

Nó đây: một [[action-potential>|điện thế hoạt động]] cao 105 mV. @fig:f5-11-spike-steps kể lại nó như một chuỗi nguyên nhân.

::: mechanism mech:f5-11-spike (Một xung trong năm bước)
1. *Nghỉ và cú đẩy.* Bên trong tăng 15 mV. Vài cổng $m$ mở ra.
2. *Bùng lên.* Sodium đi vào và nâng điện thế, điều này lại mở thêm cổng $m$. Cú đẩy tự nuôi chính nó.
3. *Đỉnh.* Lối sodium gần như là lối mở duy nhất, nên điện thế dừng ngay dưới điểm của sodium. Các cổng $h$ đang đóng lại.
4. *Đi xuống.* $h$ chặn sodium lại, potassium đi ra qua các cửa $n$ mở muộn, và điện thế tụt xuống.
5. *Chỗ trũng và hồi phục.* Các cổng $n$ đóng chậm. Trong vài mili giây, potassium kéo điện thế xuống *dưới* mức nghỉ, và $h$ phần lớn vẫn còn đóng.

::: figure fig:f5-11-spike-steps {fig=f5-11-spike-steps width=1 alt="Phía trên, năm hình nhỏ của một màng có một kênh sodium và một kênh potassium. 1: cả hai đóng. 2: sodium đi vào. 3: cổng chậm của sodium đang đóng lại. 4: sodium bị chặn, potassium đi ra. 5: potassium vẫn mở, sodium bị chặn. Phía dưới, điện thế tính được trong 10 mili giây, với các số 1 đến 5 trên đường cong."}
Chuỗi nguyên nhân. Một kênh thay cho trung bình của hàng nghìn kênh. Đường cong được tính từ các phương trình cho một cú đẩy 15 mV ở 6,3 °C.
:::
:::

## Vì sao một cú đẩy nhỏ thất bại

Đẩy 6 mV thì điện thế lắng trở lại. Đẩy 7 mV thì có một xung đầy đủ. Đâu đó ở giữa có một *ngưỡng*. Không phương trình nào có dòng chữ "ở 6,5 mV thì phát xung". Ngưỡng đến từ một cuộc đua. Cú đẩy mở $m$, và sodium nâng điện thế. Cũng cú đẩy ấy mở $n$, và $h$ bắt đầu đóng. Nếu dòng sodium sớm thắng các dòng khác, điện thế bùng lên. Nếu không, nó tắt, vì thời gian đứng về phía $n$ và $h$. @fig:f5-11-threshold cho thấy cả hai kết cục của cuộc đua.

::: figure fig:f5-11-threshold {fig=f5-11-threshold width=1 alt="Hình a: điện thế trong 6 mili giây sau bốn cú đẩy. Sau cú đẩy 90 nó lên ngay 108, sau cú đẩy 15 nó lên 105 lúc 1,2 mili giây. Sau cú đẩy 7 nó chờ hai mili giây rồi vọt lên 102. Sau cú đẩy 6 nó lắng xuống dưới số không. Hình b: điện thế lớn nhất theo cú đẩy từ 0 đến 20 mili vôn, với một bước nhảy ở 6,5 lên khoảng 100."}
Một khác biệt nhỏ ở cú đẩy, một khác biệt lớn ở đáp ứng. (a) Bốn cú đẩy trong mô hình ở 6,3 °C. Đường của 6 mV là đường đứt. (b) Điện thế cao nhất đạt được sau cú đẩy, cho 80 cú đẩy khác nhau.
:::

Đỉnh của xung hầu như không phụ thuộc vào cú đẩy: 102 mV sau cú đẩy 7, 105 mV sau cú đẩy 15. Ở sợi trục sống, ngưỡng nằm gần 8 mV [@hodgkin1952].

Các phương trình đều trơn, nên bước nhảy ở hình (b) không phải là chỗ đứt thật sự. Có một cú đẩy cho đáp ứng 50 mV, nhưng bạn phải đặt nó chính xác đến một phần trăm nghìn mili vôn. Một công tắc có hai trạng thái nghỉ ([[bistability|tính lưỡng ổn]], Chương 7). Dây thần kinh có một, và mọi xung đều trở về đó.

## Vì sao xung tiếp theo phải chờ

Hãy đẩy lần thứ hai, ít lâu sau lần thứ nhất. Trước khoảng 5 ms, không cú đẩy nào tạo ra xung, vì các cổng $h$ còn đóng và các cửa $n$ còn mở. Sau 6 ms cần 64 mV, sau 8 ms cần 34 mV, và sau 12 ms cần 13 mV. Không ai đặt vào mô hình một quy tắc nào về sự chờ đợi. Đó là trí nhớ của các cổng chậm. Sợi trục được ghi lúc đầu cũng không cho xung thứ hai, rồi sau đó cho những xung nhỏ [@hodgkin1952].

## Đặt bên cạnh dây thần kinh

Chiều cao, độ dài, đoạn chân chậm chạp sau một cú đẩy nhỏ và chỗ trũng đều giống các xung ghi được [@hodgkin1952]. Các tác giả cũng liệt kê những gì *không* khớp. Điện thế tính ra giảm ít hơn trong một phần mười mili giây đầu sau cú đẩy. Đỉnh tính ra nhọn hơn, và có một cái gờ nhỏ ở đoạn đi xuống mà dây thần kinh không có.

::: lab lab:f5-11-run-the-squid (Chạy lại con mực) {kind=data data=squid-nerve minutes=60}
*Câu hỏi.* Các phương trình do người khác gõ vào máy có cho ra những đường cong của bài báo không?

*Dự đoán của bạn.* Trước khi bắt đầu, hãy ghi ra đỉnh của xung cho các cú đẩy 90, 15, 7 và 6 mV.

*Các bước.*

1. Mở thư mục `squid-nerve` trong phần dữ liệu của tập này. Mô hình ở đó là BIOMD0000000020 của BioModels, một bộ sưu tập mô hình công khai [@malik2020].
2. Bằng tay: vẽ mức đo được của $n$ trong `gates.csv` theo điện thế. Thêm công thức ở ba điện thế.
3. Bằng tay: tính hàng tiếp theo của bảng quay tay, cho 0,25 ms.
4. Nếu bạn có máy tính: đưa @eq:f5-11-model và sáu tốc độ vào một bảng tính, mỗi dòng ứng với 0,05 ms, 200 dòng.
5. Chạy nó cho bốn cú đẩy và so các đỉnh với `spikes.csv`.
6. Đổi bước thành 0,025 ms, rồi thành 0,1 ms.

*Điều bạn nên thấy.* Cú đẩy 15 mV cho đỉnh gần 106,6 mV với bước 0,05 ms, và gần 106,1 với bước 0,025 ms. Giá trị đúng là 105,4. Với bước 0,1 ms, các con số lớn lên không dừng. Đó là lỗi của bước tính, không phải của dây thần kinh.

*Điều gì có thể sai.* Dấu: tệp mô hình đếm điện thế theo chiều ngược lại. Tốc độ $\alpha_n$ ở đúng 10 mV và $\alpha_m$ ở đúng 25 mV chia không cho không.

*Tiếp theo.* Làm tiếp với @exr:f5-11-weaken.
:::

::: check chk:f5-11-frozen-gates
Giả sử $h$ ở nguyên giá trị lúc nghỉ, và chỉ $m$ và $n$ chuyển động. Điện thế có trở về mức nghỉ sau cú đẩy không? Trước hết hãy dự đoán, rồi nêu lí do.
:::
