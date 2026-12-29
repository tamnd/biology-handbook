---
title: Thung lũng của những kết quả khớp
source: content/F5-mathematical-models-in-biology/14-fitting/06-the-valley-of-fits.md
source_hash: "6c400eff"
translator: agent:f5-ch14
reviewed_by: ""
---

Một đồng nghiệp đang vội chỉ đo ba ống loãng nhất: 5,2, 10,4 và 20,8. Các tốc độ là những con số bạn đã biết: 8,7, 14,7 và 21,1. Chương trình khớp quy luật mà không kêu ca gì, rồi trả về tốc độ cao nhất 39,7 và điểm nửa 18,2.

Đó gần như là đáp án của cả bảy ống. Người đồng nghiệp ấy gặp may hay làm đúng?

## Những cặp số khớp cũng tốt như vậy

Hãy hỏi dữ liệu thay vì hỏi chương trình. Cố định những điểm nửa khác, tìm tốc độ cao nhất tốt nhất cho mỗi điểm, rồi nhìn ba tốc độ mà cặp số ấy dự đoán.

| Điểm nửa | Tốc độ cao nhất tốt nhất | Tốc độ ở 5,2 | ở 10,4 | ở 20,8 | ở 333 |
| --- | --- | --- | --- | --- | --- |
| đo được | | 8,7 | 14,7 | 21,1 | (36,4) |
| 12 | 32,2 | 9,7 | 14,9 | 20,4 | 31,1 |
| 18 | 39,5 | 8,9 | 14,5 | 21,2 | 37,5 |
| 30 | 53,6 | 7,9 | 13,8 | 21,9 | 49,2 |

Cặp (30; 53,6) trượt khỏi mỗi tốc độ trong ba tốc độ chưa tới một miliđộ. Cặp (12; 32,2) trượt hơn thế chẳng bao nhiêu. Với sai số 0,67, bạn không loại được cặp nào. Nhưng ở 333 thì hai cặp cách nhau 18. Ba ống loãng không nhìn được xa tới đó.

Quy tắc của mục trước cho điểm nửa một khoảng từ 11,9 đến 29,4. Cả bảy ống đã cho 16,0 đến 19,9. Người đồng nghiệp đã gặp may.

## Vì sao các cặp xếp thành hàng

Các cặp tốt không nằm rải rác. Khi điểm nửa tăng, tốc độ cao nhất tăng theo. Quy luật cho thấy vì sao. Trong một ống loãng, $s$ nhỏ bên cạnh $K_\mathrm{M}$, nên $K_\mathrm{M} + s$ gần bằng $K_\mathrm{M}$, và

$$ v \approx \frac{V_\mathrm{max}}{K_\mathrm{M}}\,s . $$ {#eq:f5-14-thin}

Hai tham số chỉ xuất hiện dưới dạng một *tỉ số*. Nhân đôi cả hai thì tốc độ giữ nguyên. Cặp (20; 40) và cặp (200; 400) đều có tỉ số 2. Với một ống có 1 đơn vị đường, cặp đầu cho $40/21 = 1.90$ và cặp sau cho $400/201 = 1.99$.

*Nói bằng lời.* Khi có ít đường, gần như enzyme nào cũng đứng không. Tốc độ phụ thuộc vào việc một enzyme trống bắt một phân tử đường giỏi tới đâu, còn tốc độ cao nhất thì chẳng bao giờ lộ ra.

Bây giờ hãy vẽ tấm bản đồ của người đi bộ: điểm nửa sang phải, tốc độ cao nhất lên trên, và tô bóng mọi cặp mà dữ liệu không loại được. Với cả bảy ống, vùng tô bóng là một hình bầu dục nhỏ. Với ba ống loãng, nó là một thung lũng dài và hẹp (@fig:f5-14-valley). Đi *ngang* thung lũng thì độ lệch tăng nhanh, nên tỉ số được biết rõ. Đi *dọc* theo nó thì đáy gần như bằng phẳng.

::: figure fig:f5-14-valley {fig=f5-14-valley width=1 alt="Hai tấm bản đồ, điểm nửa từ 0 đến 60 theo chiều ngang và tốc độ cao nhất từ 20 đến 80 theo chiều đứng. Phần a, cả bảy ống: một hình bầu dục nhỏ nằm nghiêng quanh một chấm ở 17,9 và 39,1. Phần b, ba ống loãng nhất: một dải dài, hẹp, hơi cong, bắt đầu gần 11 và 31 rồi đi lên về bên phải tới khoảng 34 và 58, với một chấm ở 18,2 và 39,7. Một dải đứt nét cho hai ống loãng nhất đi tiếp tới mép trên bên phải của bản đồ."}
Những cặp mà dữ liệu không loại được, với sai số 0,67. (a) Cả bảy ống. (b) Ba ống loãng nhất, tô bóng, và hai ống loãng nhất, đứt nét: ở đây thung lũng ra khỏi bản đồ và không có đầu trên. Chấm: các cặp tốt nhất. Xét cả hai tham số cùng lúc, độ lệch được phép tăng $5.99\,\sigma^2$. Dữ liệu từ [@michaelis1913].
:::

Với hai ống loãng nhất, thung lũng không hề có điểm cuối. Điểm nửa 60 với tốc độ cao nhất 101 cũng tốt như 18 với 40. Điểm nửa 1 000 cũng vậy. Cặp tốt nhất vẫn là một cặp chính xác, 23,5 và 47,7. Chương trình in nó ra với bốn chữ số, mà nó gần như chẳng có nghĩa gì.

## Tiếp theo là ống nào?

Thung lũng cũng mách bạn phải làm gì. Hãy lấy hai cặp ở hai đầu của nó và hỏi *dự đoán của chúng khác nhau nhiều nhất ở đâu*. Trong bảng trên, đó là ở 333. Vậy ống tiếp theo phải đặc. Với enzyme này, một ống ở 333 thu hẹp điểm nửa nhiều hơn cả mười ống loãng thêm vào.

Theo chiều kia cũng vậy. Ba ống đặc nhất cố định độ cao, và chúng để điểm nửa nằm đâu đó từ 8 đến 37. Vậy muốn tìm một mức, hãy đo ở chỗ đường cong nằm ngang. Muốn tìm một điểm nửa, hãy đo ở cả hai phía của nó.

Đây không phải nỗi khổ riêng của enzyme. Ryan Gutenkunst và các đồng sự đã xem xét các mô hình tế bào trong những bài báo đã công bố, nhiều mô hình có hàng chục tham số. Trong mô hình nào cũng có vài tổ hợp tham số được dữ liệu cố định tốt, còn những tổ hợp khác thì hầu như không [@gutenkunst2007]. Cũng có một điều an ủi. Một mô hình có thể dự đoán tốt dù từng tham số của nó được biết rất kém. Với 8 đơn vị đường, cặp (12; 32,2) cho 12,9 và cặp (30; 53,6) cho 11,3, gần như nhau. Vậy người đồng nghiệp có thể công bố dự đoán này, và phải đo thêm trước khi nói bất cứ điều gì về 333.

::: check chk:f5-14-same-ratio
Ba sinh viên báo cáo điểm nửa và tốc độ cao nhất là 10 và 20, 50 và 100, rồi 60 và 90. Mọi ống đều có chưa tới 1 đơn vị đường. Hai báo cáo nào khó mà phân biệt được, và vì sao?
:::

::: check chk:f5-14-logistic-early
Ai đó khớp một đường cong tăng trưởng trong cảnh đông đúc (Chương 4, Giới hạn của tăng trưởng) với một mẻ nuôi mới đạt một phần mười sức chứa của nó. Tham số nào sẽ được cố định tốt, và tham số nào sẽ nằm trong một thung lũng?
:::
