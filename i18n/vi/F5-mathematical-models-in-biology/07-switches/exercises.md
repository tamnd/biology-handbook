---
title: Bài tập
source: content/F5-mathematical-models-in-biology/07-switches/exercises.md
source_hash: "f7f1ba1c"
translator: agent:f5-ch07
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Khi bài không cho con số nào của tế bào, hãy lấy $g = 0.5$ mỗi giờ, $K_\mathrm{half} = 100$ bản sao và số mũ 2. Mọi con số như thế là số tự đặt. Một chiếc máy tính bỏ túi là đủ.

::: exercise exr:f5-07-name-the-sign {level=1 kind=context}
Hãy nêu dấu của từng vòng, và nói trong một câu một cú đẩy nhẹ gây ra điều gì.

1. Protein A chặn gene của B, B chặn gene của C, và C chặn gene của A.
2. Băng phản xạ ánh sáng Mặt Trời. Ít ánh sáng hơn thì mặt đất ấm ít hơn, và mặt đất lạnh giữ được nhiều băng hơn.
3. Dạ dày đầy làm hết đói, và cơn đói làm bạn ăn.
:::

::: exercise exr:f5-07-mean-of-two {level=1 kind=computation}
Một bình có hai loại vi khuẩn. Một con đầy có 5 000 đơn vị của một enzyme, và một con rỗng có 10. Một phần tư số vi khuẩn là đầy.

1. Giá trị trung bình là bao nhiêu?
2. Trong 100 vi khuẩn, bao nhiêu con có lượng gần giá trị trung bình này?
:::

::: exercise exr:f5-07-table-to-states {level=1 kind=data}
Với một tế bào mới, không có tín hiệu, ai đó đã tính bảng này.

| Số bản sao | 20 | 50 | 100 | 200 | 300 |
| --- | --- | --- | --- | --- | --- |
| Tạo ra trong một giờ | 5,8 | 30 | 75 | 120 | 135 |
| Mất đi trong một giờ | 10 | 25 | 50 | 100 | 150 |

1. Các trạng thái dừng nằm giữa những cột nào? Trạng thái nào ổn định?
2. Có thêm một trạng thái dừng nào mà bảng không cho thấy không?
:::

::: exercise exr:f5-07-one-in-a-thousand {level=1 kind=estimation}
Một vi khuẩn có 10 000 bản sao của một protein không bao giờ bị phân huỷ. Nó ngừng tạo ra protein ấy và phân chia mười lần. Một con cháu có khoảng bao nhiêu bản sao đầu tiên? Sau bao nhiêu lần phân chia thì còn khoảng một bản sao?
:::

::: exercise exr:f5-07-follow-the-history {level=1 kind=context}
Một tế bào có vòng yếu của @sec:the-way-up-is-not-the-way-down bật ở tín hiệu 7,2 và tắt ở 2,4. Nó bắt đầu ở trạng thái tắt, và nó về trạng thái dừng ở mỗi tín hiệu. Các tín hiệu là 1, 5, 8, 5, 2, 5, theo thứ tự này. Hãy viết *bật* hoặc *tắt* dưới mỗi tín hiệu. Tín hiệu nào xuất hiện với cả hai câu trả lời?
:::

::: exercise exr:f5-07-induced-lose {level=2 kind=data}
Ở nồng độ duy trì, vi khuẩn đầy cần 2,38 giờ cho một lần nhân đôi. Vi khuẩn rỗng không có TMG cần 2,17 giờ [@novick1957].

1. Trong 2,17 giờ, các con rỗng nhân đôi. Các con đầy tăng theo hệ số nào trong thời gian ấy?
2. Một bình bắt đầu với cả hai loại. Tỉ số giữa số con đầy và số con rỗng giảm bao nhiêu phần trăm trong 2,17 giờ?
3. Các tác giả thấy enzyme của một bình hỗn hợp giảm khoảng 7 phần trăm mỗi thế hệ. Sau 14 thế hệ còn lại 37 phần trăm của mức đầu. Hai con số này có khớp nhau không? Có vi khuẩn nào đã tắt không?
:::

::: exercise exr:f5-07-steep-start {level=2 kind=data}
Với ít TMG, enzyme của một bình vi khuẩn rỗng tăng theo một đường thẳng. Các độ dốc, tính bằng phần của mức đầy đủ cho mỗi thế hệ, như sau [@novick1957].

| TMG, micromol mỗi lít | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- |
| Độ dốc mỗi thế hệ | 0,0051 | 0,0143 | 0,0437 | 0,0874 |

1. Từ 7 đến 10, độ dốc tăng theo hệ số nào, và TMG tăng theo hệ số nào?
2. Độ dốc đếm cái gì, nếu mỗi vi khuẩn là đầy hoặc rỗng?
3. Một độ dốc tăng nhanh như vậy có phải là bằng chứng rằng từng vi khuẩn nhảy không?
:::

::: exercise exr:f5-07-ceiling-145 {level=2 kind=computation}
Một tế bào có mức trần $k = 145$ bản sao mỗi giờ và không có tín hiệu.

1. Hãy tính $q$ và các trạng thái dừng. Trạng thái nào ổn định?
2. Hãy kiểm tra trạng thái lớn nhất bằng phương trình của mô hình.
3. Một tín hiệu nâng một tế bào rỗng lên 45 bản sao rồi ngừng. Tế bào kết thúc ở đâu? Một tế bào có $k = 125$ có kết thúc như vậy không?
:::

::: exercise exr:f5-07-faster-growth {level=2 kind=estimation}
Một tế bào có $k = 125$ bản sao mỗi giờ đang bật. Protein chỉ mất đi do tế bào lớn lên, nên $g = \ln 2$ chia cho thời gian một lần nhân đôi.

1. Thời gian nhân đôi nào ứng với $g = 0.5$ mỗi giờ?
2. Có thức ăn tốt hơn, và tế bào nhân đôi trong 50 phút. Mọi con số khác giữ nguyên. Nó có giữ được trí nhớ không?
3. Trong bài này, bạn sẽ kiểm tra giả thiết nào trước tiên ở một tế bào thật?
:::

::: exercise exr:f5-07-hour-by-hour {level=2 kind=computation}
Lấy tế bào có $k = 125$ bản sao mỗi giờ, không có tín hiệu. Hãy đi từng bước một giờ: số mới = số cũ + lượng tạo ra trừ lượng mất đi, với các tốc độ tính ở số cũ. Làm ba bước từ 40 bản sao và ba bước từ 60. Làm tròn đến một chữ số thập phân. Hai hàng số cho thấy điều gì, và vì sao một giờ là một bước thô?
:::

::: exercise exr:f5-07-test-for-memory {level=2 kind=context}
Một bài báo cho biết các tế bào gan tiếp tục tạo ra một enzyme trong hai ngày sau khi một loại thuốc đã được lấy đi. Hãy thiết kế một phép thử phân biệt trí nhớ do một vòng giữ với việc thuốc hoặc enzyme tàn đi chậm. Hãy nói bạn đo gì, đối chứng của bạn là gì, và kết quả nào sẽ là bằng chứng chống lại một vòng.
:::

::: exercise exr:f5-07-where-the-fold-starts {level=3 kind=derivation}
Trong bài, đường cong của tín hiệu theo số bản sao chỉ gập khi $q$ lớn hơn 1,54. Hãy viết $s = g\,K_\mathrm{half}\,\bigl(u - q\,u^2/(1 + u^2)\bigr)$.

1. Lấy đạo hàm theo $u$. Điều kiện nào của $q$ làm nó âm ở một chỗ nào đó?
2. Tìm $u$ mà tại đó $2u/(1 + u^2)^2$ lớn nhất, và suy ra con số.
:::

::: exercise exr:f5-07-sharper-bend {level=3 kind=derivation}
Thay số mũ 2 bằng một số $n > 1$. Hãy chứng tỏ rằng một tế bào không có tín hiệu chỉ có trạng thái bật nếu $q \ge n/(n - 1)^{(n - 1)/n}$. Thử với $n = 2$. Tính giới hạn cho $n = 4$. Điều gì xảy ra khi $n$ tiến gần 1, và điều đó khớp với bảng của các bản sao đơn lẻ ra sao?
:::

::: exercise exr:f5-07-unequal-sides {level=3 kind=computation}
Trong công tắc bập bênh, giữ mức trần của protein 1 sao cho $q_1 = 2.5$, và nâng mức trần của protein 2. Tính theo điểm nửa, hai đường là $u = q_1/(1 + v^2)$ và $v = q_2/(1 + u^2)$. Hãy vẽ cả hai đường trên giấy kẻ ô cho $q_2 = 2.5$ và cho $q_2 = 4$, mỗi đường mười điểm. Đếm các giao điểm. Trạng thái mà protein 1 dẫn trước đã ra sao, và điều này liên quan gì đến phiên bản thứ sáu của Gardner và cộng sự?
:::

::: exercise exr:f5-07-sort-the-eggs {level=3 kind=data}
Bạn có một bể trứng sẽ chín, và một phép thử rẻ cho biết một quả trứng đang "bật" hay "tắt". Bạn được dùng 200 quả trứng.

1. Hãy lập kế hoạch để tìm xem ngưỡng của các quả trứng khác nhau bao nhiêu.
2. Phép thử của bạn làm quả trứng chết. Vì sao bạn không bao giờ tìm được ngưỡng của một quả trứng riêng lẻ bằng nó?
3. Một đồng nghiệp khớp số mũ của đường cong Hill với cả nhóm, được 1,2, và nói rằng trứng không phải là công tắc. Hãy viết một câu trả lời gồm ba câu.
:::
