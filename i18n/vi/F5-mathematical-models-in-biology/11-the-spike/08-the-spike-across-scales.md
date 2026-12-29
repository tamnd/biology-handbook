---
title: Xung thần kinh qua các thang
source: content/F5-mathematical-models-in-biology/11-the-spike/08-the-spike-across-scales.md
source_hash: "3780483d"
translator: agent:f5-ch11
reviewed_by: ""
---

Cùng một xung trông khác nhau ở mỗi cỡ, và mỗi cỡ có mô hình riêng. Trong @tbl:f5-11-scales, mỗi hàng được làm từ hàng bên dưới nó.

| Cỡ | Bạn thấy gì | Bạn tính bằng gì |
|---|---|---|
| Con mực, hàng chục xăng-ti-mét | Một lớp áo co lại cùng một lúc | Tốc độ và quãng đường |
| Sợi trục, dày nửa mili mét | Một xung chạy 20 mét trên giây | @eq:f5-11-running |
| Một mảnh, một xăng-ti-mét vuông | Một xung 105 mV | Bốn phương trình |
| Một nghìn kênh | Một độ dẫn trơn | $\alpha$, $\beta$, và các luỹ thừa |
| Một kênh, vài nanômét | Những bước nhảy giữa đóng và mở | Các xác suất |

: Xung thần kinh ở năm cỡ, mỗi cỡ có cách tính riêng. {#tbl:f5-11-scales}

Bạn không cần hàng thấp nhất để làm việc với hàng ở trên nó. Vì thế bốn phương trình có thể đến trước các kênh. Chương 12, Những con số nhỏ, cho thấy ngẫu nhiên trở thành một đường cong ổn định ra sao.

## Một xung tốn bao nhiêu

Sau xung, cái bơm phải đưa sodium ra ngoài trở lại, và để làm việc đó tế bào đốt nhiên liệu. @est:f5-11-ions cho lượng ít nhất phải đi vào: 1,1 picômol trên mỗi xăng-ti-mét vuông. Các phương trình nói gì? Ở 6,3 °C chúng cho 14,5 picômol, nhiều gấp mười ba lần. Phần lớn sodium đi vào khi potassium đã đi ra, và hai dòng triệt tiêu nhau. Ở 18,5 °C, các cổng nhanh hơn và chồng lên nhau ít hơn. Khi ấy xung đang chạy cần 4,3 picômol, khoảng bốn lần lượng ít nhất [@hodgkin1952].

Điều này có đúng cho mọi dây thần kinh không? Trong một thời gian dài, người ta dùng hệ số bốn cho cả não. Ở những sợi trục mảnh của chuột cống, ở nhiệt độ cơ thể, hệ số đo được vào khoảng 1,3 [@alle2009]. Các kênh của chúng có những tốc độ khác. *Dạng* của các phương trình đi từ mực sang chuột cống vẫn dùng tốt. Các *con số* thì không, và phải đo lại cho mỗi loại dây thần kinh.

::: check chk:f5-11-cost
Xung của hai dây thần kinh có cùng chiều cao và cùng điện dung. Ở một dây, các cổng sodium đóng trước khi các cổng potassium mở. Dây nào tốn ít hơn, và vì sao?
:::
