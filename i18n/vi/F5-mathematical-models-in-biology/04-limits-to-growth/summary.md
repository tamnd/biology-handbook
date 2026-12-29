---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/summary.md
source_hash: "a8163955"
translator: agent:f5-ch04
reviewed_by: ""
---

Tăng trưởng dừng lại vì tăng trưởng của mỗi cá thể phụ thuộc vào số cá thể đang có. @fig:f5-04-summary đặt cả chương lên một trang.

::: figure fig:f5-04-summary {fig=f5-04-summary width=1 alt="Bốn phần. Trên bên trái, quy tắc: một ô tên N với một dòng đi vào, một ảnh hưởng có dấu cộng và một ảnh hưởng có dấu trừ, và phương trình logistic. Trên bên phải, tăng trưởng của mỗi cá thể theo N: một đường thẳng hạ từ r xuống tới không ở K. Dưới bên trái, tăng trưởng của cả quần thể theo N: một hình vòm có đỉnh ở một nửa của K. Dưới bên phải, N theo thời gian: một đường cong chữ S dưới mức K, dốc nhất ở một nửa của K, cùng một đường cong đứt nét không có giới hạn."}
Cả chương trên một trang: quy tắc của dòng, quy tắc ấy cho mỗi cá thể và cho cả quần thể, và đường cong sinh ra từ đó.
:::

- [Phương trình logistic]{.idx} nói rằng mỗi cá thể tăng trưởng với tốc độ $r$ nhân với phần còn trống, $1 - N/K$ (@def:f5-04-logistic-equation). Khi $N$ nhỏ, đó là tăng trưởng không giới hạn. Ở $N = K$ không gì thay đổi nữa (@sec:when-the-dish-fills).
- Hãy thử nó trên tăng trưởng của mỗi cá thể, vẽ theo số cá thể. Nấm men của Carlson cho một đường thẳng đi xuống với $r = 0.53$ mỗi giờ và $K$ gần 665 (@ev:f5-04-yeast-line).
- Cả quần thể tăng nhanh nhất ở một nửa của $K$, với tốc độ $rK/4$ (@der:f5-04-half-of-k).
- Ở mức trần, số sinh và số chết bằng nhau. Mức trần được làm từ tốc độ của cả hai, nên nó dời đi khi điều kiện thay đổi (@eq:f5-04-made-of).
- Số chỗ trống cho mỗi cá thể co lại theo những phần bằng nhau trong những khoảng thời gian bằng nhau (@eq:f5-04-free-places). Từ đó có nghiệm hình chữ S (@prop:f5-04-logistic-solution). Nó tới mức một nửa vào thời điểm của @eq:f5-04-half-time.
- Trước chỗ uốn, nhiều đường cong khớp tốt như nhau và dự báo những mức trần khác nhau hàng trăm lần (@ev:f5-04-early-rivals). Khớp tốt không chứng minh được một mô hình (@prin:f5-04-fit-not-proof).
- Thay đổi điều kiện là cách thử nguyên nhân. Nấm men trong chất lỏng luôn tươi mới đã tiếp tục lớn (@ev:f5-04-fresh-medium).
- Các mức trần cho nước Bỉ và cho Hoa Kỳ thất bại vì $K$ không giữ nguyên (@sec:forecasts-that-failed).
- Trong @lab:f5-04-duckweed, bạn tìm $r$ và $K$ từ chính số đếm của mình, và các cốc tỉa thưa cho bạn biết đám đông có phải là nguyên nhân không.
- Ở nhiều loài vật hoang dã, đường tăng trưởng cong chứ không thẳng. Với một allele đang lan ra, $K$ bằng 1 vì số học (@sec:limits-to-growth-across-scales).

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| phương trình logistic | @sec:when-the-dish-fills |

## Nhớ lại

::: check chk:f5-04-recall
1. Viết phương trình logistic và nói $r$, $K$ và dấu ngoặc có nghĩa gì.
2. Phương trình trở thành gì khi $N$ nhỏ, và thành gì ở $N = K$?
3. Đồ thị nào thử được phương trình logistic mà không cần đường cong nào theo thời gian?
4. Cả quần thể tăng nhanh nhất ở đâu, và vì sao không phải lúc đầu cũng không phải lúc cuối?
5. Ở mức trần, chuyện gì xảy ra với sinh và chết?
6. Đại lượng nào giảm theo những phần bằng nhau, và nghiệm suy ra từ đó thế nào?
7. Vì sao không ai có thể biết lượng nấm men cuối cùng từ bảy số đọc đầu tiên?
8. Chất lỏng tươi mới đã làm gì với nấm men, và điều đó nói gì về $K$?
9. Vì sao đường cong năm 1920 thất bại sau năm 1950?
10. Từ các chương trước: mũi tên liền và mũi tên đứt nét có nghĩa gì, $dN/dt = rN$ nói gì, và thời gian bán huỷ là gì?
:::
