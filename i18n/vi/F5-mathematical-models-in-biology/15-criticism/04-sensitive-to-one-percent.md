---
title: Nhạy với một phần trăm
source: content/F5-mathematical-models-in-biology/15-criticism/04-sensitive-to-one-percent.md
source_hash: "03a0da3e"
translator: agent:f5-ch15
reviewed_by: ""
---

Hãy cho tế bào một chiếc đồng hồ chạy hơi lâu quá, sao cho chiều dài của nó được nhân với 2,176 chứ không phải 2,155. Như thế là nhiều hơn một phần trăm. Trong một thế hệ không ai thấy được: 0,02 µm lúc mới sinh. Bây giờ hãy để dòng tế bào chạy tiếp. Tế bào sau bắt đầu dài hơn một phần trăm, lớn lên với cùng hệ số ấy, và lại thêm một phần trăm nữa.

$$ 1.01, \quad 1.01^2 = 1.02, \quad 1.01^{10} = 1.10, \quad 1.01^{70} = 2.01. $$

Sau 70 thế hệ các tế bào dài gấp đôi. Với chiếc đồng hồ ngắn hơn một phần trăm, chúng dài một nửa. Quy tắc đồng hồ chỉ giữ được chiều dài đứng yên khi $c f$ bằng đúng 1, mãi mãi. Không tế bào nào chính xác được như thế, và một thay đổi nhỏ về thức ăn hay hơi ấm sẽ làm nó đổ.

Vậy có một phép thử không cần dữ liệu mới nào. Hãy đổi một con số của mô hình và xem kết quả làm gì.

::: definition def:f5-15-sensitivity-analysis (Phân tích độ nhạy) {lean="none: a name for a way of working, with no statement to prove"}
**Phân tích độ nhạy** thay đổi các con số và các giả định của một mô hình, một chút hoặc trên cả khoảng mà dữ liệu cho phép, và so sánh xem kết quả thay đổi bao nhiêu theo từng thứ.
:::

Để so sánh những con số có đơn vị khác nhau, hãy dùng phần trăm. Độ nhạy $s$ của một kết quả đối với một tham số là

<!-- bhb:allow U002 the two changes are written in words, both are percentages -->
$$ s = \frac{\text{change of the result in percent}}{\text{change of the parameter in percent}}. $$ {#eq:f5-15-sensitivity}

Tử số là thay đổi của kết quả tính bằng phần trăm, mẫu số là thay đổi của tham số tính bằng phần trăm. Với $s = 1$, kết quả đi cùng nhịp với tham số. Với $s$ gần 0, kết quả chẳng bận tâm. Nếu độ lớn của $s$ lớn hơn 1 nhiều, kết quả đang đứng trên đầu một cây kim.

::: example ex:f5-15-two-sensitivities (Đồng hồ và thước đo, mỗi bên một phần trăm)
*Quy tắc đồng hồ.* Kết quả là chiều dài lúc mới sinh sau 70 thế hệ. Tăng $c$ thêm $1$ phần trăm. Kết quả được nhân với
$$ 1.01^{70} = 2.007, $$
tức là tăng 101 phần trăm, nên $s$ khoảng 100 (khung (a) của @fig:f5-15-one-percent).

*Quy tắc thước đo.* Mỗi tế bào phân chia ở $S = 4.548\ \text{µm}$ và tế bào con nhận $f = 0.464$. Vậy chiều dài lúc mới sinh là
$$ 0.464 \times 4.548\ \text{µm} = 2.110\ \text{µm}, $$
sau 1 thế hệ hay sau 70. Tăng $S$ thêm một phần trăm, thành $4.593$ µm:
$$ 0.464 \times 4.593\ \text{µm} = 2.131\ \text{µm}. $$
Đó là tăng một phần trăm, nên $s = 1$.
:::

::: figure fig:f5-15-one-percent {fig=f5-15-one-percent width=1 alt="Hai khung với chiều dài trung bình lúc mới sinh từ 0 đến 5 micrômét theo thế hệ từ 0 đến 70. Khung a, đồng hồ: từ 2,1 micrômét một đường leo lên 4,2, một đường nằm ngang, và một đường tụt xuống 1,0. Khung b, thước đo: ba đường nằm ngang sát nhau đến mức gần như là một đường ở 2,1."}
Cả hai mô hình khi tham số tăng một phần trăm, khi đúng như đã khớp, và khi giảm một phần trăm. (a) Quy tắc đồng hồ. (b) Quy tắc thước đo. Các đường vẽ từ hai quy tắc, không có ngẫu nhiên.
:::

Độ nhạy bằng 100 cho bạn biết điều gì? Có hai cách đọc. Nếu bạn biết kết quả thật đứng yên, như ở đây, thì mô hình đang thiếu một thứ giữ cho nó đứng yên. Nếu bạn chưa biết kết quả, dự báo của bạn chẳng đáng bao nhiêu cho đến khi con số này được đo thật cẩn thận. Trong cả hai trường hợp, bạn đã biết phải nhìn vào đâu tiếp theo.

## Những con số do chính bạn chọn

Một mô hình không chỉ dựa vào tham số. Có người đã quyết định tế bào nào được tính và chiều dài được đọc từ ảnh ra sao. Hãy đổi cả những lựa chọn này.

Hãy lấy độ dốc 0,93 của @sec:residuals-with-a-pattern. Vài tế bào không phân chia đúng lúc và lớn thành những sợi dài, đến 15,7 µm. Có nên tính chúng không? Đây là độ dốc ở 37 °C theo các quy định khác nhau.

| Tế bào bị loại | Bao nhiêu | Độ dốc của chiều dài lúc phân chia theo chiều dài lúc mới sinh |
| --- | --- | --- |
| không loại | 0 | 0,93 |
| sinh ra dài trên 3 µm | 292 | 0,82 |
| phân chia khi dài trên 7 µm | 146 | 0,80 |
| quy định của Tanouchi và cộng sự về các sợi dài | 32 trong 11 200 | 0,87 |

Ba dòng đầu là lần chạy của chúng tôi. Dòng cuối là độ dốc mà nhóm này in năm 2015 cho cùng những dòng tế bào ấy [@tanouchi2015]. Khoảng tin cậy 95 phần trăm mà họ đưa ra đi từ 0,84 đến 0,90. Việc chọn tế bào làm độ dốc dịch đi nhiều hơn khoảng này. Vì thế một báo cáo trung thực nêu quy định loại tế bào, và cho thấy kết quả theo nhiều hơn một quy định.

Nhưng cả bốn độ dốc đều nằm xa 2,155 và xa 0. Các con số dịch theo lựa chọn. Phán quyết về quy tắc đồng hồ và quy tắc thước đo thì không.

::: example ex:f5-15-the-outline (Một hằng số thuộc về phương pháp)
Các chiều dài lấy từ đường viền của ánh sáng trong mỗi tế bào, và ngưỡng thấp hơn cho đường viền dài hơn [@tanouchi2017]. Giả sử, như một trường hợp bịa ra, đường viền cộng thêm $0.2$ µm vào mỗi chiều dài. Khi đó các trung bình thật là $1.911$ µm và $4.348$ µm, và
$$ c = \frac{4.348\ \text{µm}}{1.911\ \text{µm}} = 2.275 $$
thay vì 2,155. Hệ số của quy tắc đồng hồ dịch đi 5,6 phần trăm. Độ dốc 0,93 không hề dịch, vì một hằng số dời cả đám chấm đi mà không xoay nó.
:::

## Đổi từng thứ một thì chưa đủ

Người ta quen đổi mỗi lần một con số, giữ mọi con số khác ở giá trị tốt nhất. Như thế là nhìn một điểm trong một căn phòng lớn. Hai con số cùng nhau có thể làm điều mà không con số nào tự làm được: nếu tế bào cần *một trong hai* tín hiệu, bỏ đi một tín hiệu sẽ không cho thấy gì. Andrea Saltelli và cộng sự đã xem những bài báo được trích dẫn nhiều có phân tích độ nhạy. Trong 42 phần trăm số đó, các đầu vào chưa được khảo sát trên khoảng của chúng [@saltelli2019]. Vậy hãy đổi cả từng cặp, và dùng khoảng mà dữ liệu cho phép thay vì một phần trăm.

::: check chk:f5-15-half-a-percent
Trong quy tắc đồng hồ, lấy hệ số $c$ lớn hơn nửa phần trăm. Sau 70 thế hệ các tế bào dài quá bao nhiêu lần, và sau 1 000 thế hệ thì sao?
:::
