---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/13-space/summary.md
source_hash: "d372d39d"
translator: agent:f5-ch13
reviewed_by: ""
---

@fig:f5-13-summary đặt cả chương lên một trang.

::: figure fig:f5-13-summary {fig=f5-13-summary width=1 alt="Hai nửa. Ở trên, dưới dòng chữ tăng trưởng và di chuyển: một mặt sóng ở ba thời điểm từ trái sang phải, với mũi tên mang tên hai căn r D. Ở dưới, dưới dòng chữ hai chất: một ô tên hoạt hoá và một ô tên ức chế, với các mũi tên đứt nét. Chất hoạt hoá có một mũi tên dấu cộng về chính nó và một mũi tên dấu cộng tới chất ức chế, chất ức chế có một mũi tên dấu trừ tới chất hoạt hoá. Bên cạnh là một mũi tên hai đầu ngắn cho chất hoạt hoá, một mũi tên hai đầu dài cho chất ức chế, và một dãy sọc."}
Trộn cùng với tăng trưởng cho một mặt sóng biết chạy. Trộn hai chất có tầm vươn khác nhau có thể cho một hoa văn đứng yên.
:::

Diện tích vùng đất có chuột xạ hương tăng ngày càng nhanh, nhưng căn của diện tích tăng theo một đường thẳng, 11,3 kilômét mỗi năm (@ev:f5-13-muskrat-map, @fig:f5-13-radius).

Chỉ trộn thì quá chậm để làm được điều ấy. Đồi mất đi và chỗ trũng được thêm (@def:f5-13-bend), và bề rộng của một đám tăng theo căn của thời gian (@mod:f5-13-diffusion).

Thêm sinh và chết, nó trở thành một phương trình phản ứng khuếch tán (@def:f5-13-reaction-diffusion). Từ một nơi đã đầy, một mặt sóng chạy ra và giữ nguyên hình dạng, tức một sóng chạy (@def:f5-13-travelling-wave). Một gene có lợi thế tuân theo cùng phương trình ấy.

Khi bắt đầu ở một nơi, mặt sóng chọn tốc độ thấp nhất có thể, $2\sqrt{rD}$ (@prin:f5-13-lowest-speed). Giới hạn $K$ không có trong đó.

Trong một cái kênh với những tế bào đơn độc, tốc độ được biết trước cuộc đua, và nó đúng (@ev:f5-13-ciliate-front). Với chuột xạ hương, dự đoán là một khoảng rộng (@ex:f5-13-muskrat-range). Vài bước nhảy dài làm công thức gãy (@est:f5-13-oak-steps).

Hai chất lan với tốc độ khác nhau có thể làm một sự khác biệt lớn lên (@mech:f5-13-pattern-from-mixing, @def:f5-13-diffusion-driven). Chỉ một bề rộng ở mức giữa lớn lên, nên hoa văn giữ khoảng cách của nó khi cơ thể to ra (@fig:f5-13-patterns).

Ở động vật thật, câu trả lời mỗi nơi một khác. Các gờ bị cắt trong vòm miệng chuột nhắt xử sự như ý tưởng ấy nói (@ev:f5-13-palate), một phôi cá ngựa vằn sống được mà không cần nó, và các sọc của ruồi thì được tạo ra từng sọc một (@sec:turing-and-real-animals).

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| phương trình phản ứng khuếch tán | @sec:growth-joins-the-mixing |
| sóng chạy | @sec:how-fast-the-front-runs |
| mất ổn định do khuếch tán | @sec:spots-from-two-substances |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $N$ | số lượng trong một ô, hay mật độ ở một nơi | 1/km | @sec:mixing-gets-slower-and-slower |
| $K$ | mật độ mà ở đó số sinh và số chết cân bằng | 1/km | @sec:growth-joins-the-mixing |
| $m$ | phần đi sang mỗi phía trong một bước | 1 | @sec:mixing-gets-slower-and-slower |
| $D$ | hệ số khuếch tán | km²/năm | @sec:mixing-gets-slower-and-slower |
| $r$ | tốc độ tăng trưởng tính trên mỗi con khi có ít con | 1/năm | @sec:growth-joins-the-mixing |
| $p$, $s$ | tỉ lệ của một allele, lợi thế của nó trong một thế hệ | 1 | @sec:growth-joins-the-mixing |
| $a$ | độ dốc của rìa | 1/km | @sec:how-fast-the-front-runs |
| $v$ | tốc độ của mặt sóng | km/năm | @sec:how-fast-the-front-runs |
| $u$, $w$ | chất hoạt hoá và chất ức chế, tính từ mức cân bằng | 1 | @sec:spots-from-two-substances |
| $D_u$, $D_w$ | hệ số khuếch tán của chất hoạt hoá và của chất ức chế | 1/giờ, tính theo tế bào bình phương | @sec:spots-from-two-substances |
| $L$ | khoảng cách từ sọc này đến sọc kế tiếp, hay kích thước của một nơi | tế bào, km | @sec:spots-from-two-substances |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Ba câu hỏi cuối quay lại các chương trước.

::: check chk:f5-13-recall
1. Làm sao biến bản đồ của một vùng sống thành một con số cho mỗi năm, và khi ấy chuột xạ hương cho thấy gì?
2. Bề rộng của một đám chỉ trộn phụ thuộc vào thời gian như thế nào?
3. Mỗi phần trong hai phần của một phương trình phản ứng khuếch tán làm gì?
4. Tốc độ của mặt sóng là gì, và đại lượng quen thuộc nào không có trong đó?
5. Hãy nêu một điều làm mặt sóng thật nhanh hơn công thức, và một điều làm nó chậm hơn.
6. Chất hoạt hoá và chất ức chế làm gì, và chất nào phải lan nhanh hơn?
7. Người ta thấy gì sau vết cắt trên vòm miệng chuột nhắt, và điều đó loại trừ ý tưởng nào?
8. Chương 4, Giới hạn của tăng trưởng: một quần thể tăng trưởng logistic xử sự ra sao khi gần $K$?
9. Chương 5, Đường pha và mặt phẳng pha: làm sao phân biệt một điểm bền với một điểm không bền?
10. Chương 12, Những con số nhỏ: vì sao một nhóm nhỏ có thể chết hết dù trung bình mỗi con có hơn một con non?
:::
