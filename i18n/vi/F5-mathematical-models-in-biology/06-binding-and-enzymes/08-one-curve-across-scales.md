---
title: Một đường cong qua các thang độ lớn
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/08-one-curve-across-scales.md
source_hash: "8f656556"
translator: agent:f5-ch06
reviewed_by: ""
---

Có một hình dạng cứ trở đi trở lại suốt chương: $x/(K + x)$, hay người chị em dốc hơn của nó, có thêm một luỹ thừa. Số chỗ thì có hạn, và mỗi chỗ bận trong một thời gian.

*Một cặp phân tử.* Điểm nửa nhỏ nhất và lớn nhất trong bảng khác nhau mười triệu lần.

| Ai đợi | Đợi gì | Điểm nửa | Số mũ của đường cong được dùng |
| --- | --- | ---: | ---: |
| một gene của phôi ruồi giấm | protein Bicoid [@gregor2007] | \qty{8}{nmol/L} | 5 |
| một thụ thể của nấm men | alpha-factor [@raths1988] | \qty{22}{nmol/L} | 1 |
| động cơ của *E. coli* | CheY-P [@yuan2013] | \qty{3.1}{µmol/L} | 10 tới 21 |
| rubisco trong một chiếc lá | RuBP tự do [@lawlor2002] | \qty{20}{µmol/L} | 1 |
| catalase của nấm men | hydrogen peroxide [@switala2002] | \qty{94}{mmol/L} | 1 |

*Một tế bào.* Có nhiều đường hơn thì vi khuẩn sinh trưởng nhanh hơn, nhưng không phải là vô hạn. Năm 1949, Jacques Monod mô tả đường cong ấy bằng cùng một công thức, với tốc độ sinh trưởng ở chỗ của $v$ [@monod1949]. Ở đây nó là một đường cong mà người ta thấy là khớp. Không ai suy ra nó từ một enzyme.

*Một con vật.* Một con thú săn mồi cần thời gian để bắt và ăn mỗi con mồi. Năm 1959, C. S. Holling viết số bữa ăn tăng theo số con mồi ra sao, và đó lại là @eq:f5-06-mm [@holling1959]. Con thú đang rảnh là enzyme tự do, và con thú đang ăn là cặp. Chương 9, Hai loài, hỏi một con thú săn mồi như vậy làm gì với bầy mồi.

*Một cái phôi.* Trong trứng của ruồi giấm, Bicoid đậm đặc ở đầu trước và loãng ở đuôi. Dọc theo trứng, cứ mỗi bước như nhau thì nồng độ của nó lại giảm cùng một số lần. Một gene đáp ứng với luỹ thừa năm sẽ vạch một đường biên ngang qua phôi. Tập D1 gọi một chất như vậy là một [[morphogen>|morphogen]]. Một bài tập sẽ tính xem đường biên ấy rộng chừng nào.

Vậy một hình dạng không có nghĩa là một cơ chế. Đường cong chỉ nói: *ở đây có một thứ có hạn, và nó cần thời gian.*

::: check chk:f5-06-hunter
Trong bức tranh coi con thú săn mồi là một enzyme, $V_\mathrm{max}$ là gì và $K_\mathrm{M}$ là gì? Hãy nói bằng lời.
:::
