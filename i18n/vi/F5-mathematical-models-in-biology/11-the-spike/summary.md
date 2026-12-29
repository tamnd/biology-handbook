---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/11-the-spike/summary.md
source_hash: "250558c8"
translator: agent:f5-ch11
reviewed_by: ""
---

@fig:f5-11-summary cho thấy cái vòng mà chương này đã tháo ra rồi lắp lại.

::: figure fig:f5-11-summary {fig=f5-11-summary width=1 alt="Một ô cho điện thế V và ba ô: m nhanh, h chậm, n chậm. Hai mũi tên đứt nét nối mỗi ô với V. Với m, cả hai mang dấu cộng. Với h, mũi tên đi đến nó mang dấu trừ và mũi tên trở về mang dấu cộng. Với n, mũi tên đi đến nó mang dấu cộng và mũi tên trở về mang dấu trừ. Bên cạnh là một xung với ba điểm đánh dấu: m mở, h đóng, n mở."}
Xung trong một bức tranh. Dấu cộng nghĩa là cái thứ nhất càng nhiều thì cái thứ hai càng nhiều, còn dấu trừ nghĩa là càng ít. Hai dấu giống nhau đẩy điện thế đi tiếp, và hai dấu khác nhau đưa nó trở lại.
:::

Con mực có một sợi thần kinh dày nửa mili mét, và một dây dẫn luồn vừa vào trong. Trong một xung, bên trong lên trên số không, và độ tăng của nó phụ thuộc vào sodium bên ngoài (@sec:a-squid-with-a-giant-nerve, @ev:f5-11-sodium).

Màng là một mạch điện: một lớp màng mỏng giữ điện tích, và những chỗ rò cho mỗi loại ion, mỗi chỗ có lực đẩy riêng (@fig:f5-11-circuit). Độ dẫn là độ mở của một chỗ rò (@def:f5-11-conductance). Điện thế đi đến trung bình của ba lực kéo, có trọng số là các độ dẫn (@eq:f5-11-voltage, @eq:f5-11-pull).

Kẹp điện thế cắt vòng nguyên nhân. Ở một điện thế được giữ, các thay đổi của dòng điện là các thay đổi của độ dẫn (@mech:f5-11-clamp). Sodium tăng sớm rồi lại giảm, potassium tăng muộn và ở lại. Điện thế mở các lối (@ev:f5-11-clamp).

Biến cổng là phần các cổng đang mở (@def:f5-11-gate). Bốn cổng trong một cửa cho đoạn đầu bằng phẳng của $n^4$, còn ba cổng nhanh với một cổng chậm cho ô cửa sổ ngắn của $m^3h$ (@fig:f5-11-gates, @fig:f5-11-rates).

Bốn phương trình cùng nhau tạo ra xung, ngưỡng, chỗ trũng và thời gian chờ, mặc dù không điều nào trong số này được đưa vào từ đầu (@mod:f5-11-spike, @mech:f5-11-spike, @fig:f5-11-threshold). Một cú đẩy nhỏ thất bại vì các cổng chậm thắng cuộc đua.

Dòng điện dọc bên trong làm xung chạy. Một con số $K$ vừa khớp, và tốc độ là $\sqrt{Ka/(2\rho C)}$: tính được 18,8 mét trên giây, đo được 21,2 (@ex:f5-11-speed). Tốc độ tăng theo căn bậc hai của độ dày (@sec:how-fast-the-spike-runs).

Các phương trình không thể nói các cổng là gì. Các kênh đơn lẻ thì nhảy, và các luỹ thừa là xác suất (@ev:f5-11-single-channel). Người ta đã tìm thấy bốn tiểu đơn vị, nhưng cổng $h$ độc lập thì sai (@sec:the-channels-came-later).

Cùng một xung có một mô hình khác ở mỗi cỡ, và cái giá của nó khác nhau giữa các dây thần kinh (@tbl:f5-11-scales). Các ý tưởng sai lẫn lộn điện thế với nồng độ, và các cổng với cái bơm (@sec:the-spike-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| độ dẫn của màng | @sec:the-membrane-as-a-circuit |
| biến cổng | @sec:the-gates-of-the-spike |

## Nhắc lại

::: check chk:f5-11-recall
Hãy gấp sách lại và trả lời từ trí nhớ.

1. Phần nào của màng đóng vai trò tụ điện?
2. Độ dẫn của màng là gì?
3. Vì sao kẹp điện thế giữ yên điện thế?
4. Biến cổng chỉ điều gì?
5. Cho mức và hằng số thời gian của một cổng có các tốc độ $\alpha$ và $\beta$.
6. Vì sao $n^4$ có đoạn đầu bằng phẳng?
7. Hai việc nào đưa điện thế xuống sau đỉnh?
8. Vì sao một cú đẩy dưới ngưỡng thất bại?
9. Tốc độ của xung tăng theo độ dày của sợi trục ra sao?
10. Một đường cong khớp tốt cho thấy điều gì, và còn bỏ ngỏ điều gì?
:::
