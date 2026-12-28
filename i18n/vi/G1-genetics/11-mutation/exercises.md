---
title: Bài tập
source: content/G1-genetics/11-mutation/exercises.md
source_hash: f87bb050
translator: agent:g1-c1-11
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi tần số, hãy giữ trong đầu trên mỗi gene mỗi thế hệ, và với mỗi đường hãy hỏi trước: nó có thẳng không, và nó có đi qua gốc không?

::: exercise exr:g1-11-terms {level=1 kind=context}
Hãy ghép mỗi thuật ngữ với nghĩa của nó: đột biến điểm, tác nhân gây đột biến, đột biến tự phát, đột biến cảm ứng, đột biến thuận, đột biến nghịch, tần số đột biến, sàng lọc di truyền.

1. Một thay đổi ở một chữ cái đơn lẻ của DNA.
2. Một tác nhân nâng tần số đột biến.
3. Một đột biến xảy ra tự nó, không có nguyên nhân bên ngoài.
4. Một đột biến do một tác nhân bên ngoài gây ra.
5. Một đột biến phá một gene đang làm việc.
6. Một đột biến vá một gene bị hỏng trở lại làm việc.
7. Khả năng, trên mỗi gene mỗi thế hệ, một đột biến mới xuất hiện.
8. Một cuộc tìm kiếm qua nhiều sinh vật để tìm những con hiếm mà kiểu hình đã thay đổi.
:::

::: exercise exr:g1-11-forward-vs-reverse {level=1 kind=context}
Với gần như mọi gene, tần số đột biến thuận cao hơn tần số nghịch.

1. Hãy giải thích vì sao, theo số cách phá một gene và số cách vá nó.
2. Một sàng lọc thu chủ yếu các cá thể đột biến thuận. Vì sao tần số thuận cao hơn giúp cho sàng lọc?
3. Một đột biến nghịch là bất khả, hay chỉ hiếm hơn? Hãy nói nó sẽ phải làm gì.
:::

::: exercise exr:g1-11-not-bad {level=1 kind=context}
Một người bạn nói mọi đột biến đều có hại.

1. Hãy cho lí do vì sao phần lớn đột biến điểm mới không có hại cũng không có lợi.
2. Hãy nêu một cách một đột biến có thể có ích cho một quần thể theo thời gian.
3. Nghiên cứu ở mục nào cho thấy một đứa trẻ mang nhiều đột biến mới, phần lớn không được chú ý?
:::

::: exercise exr:g1-11-read-the-line {level=2 kind=computation}
Đường liều-đáp của Muller thẳng và đi qua gốc: không có liều, chỉ có nền tự phát; mỗi đơn vị liều thêm cùng một lượng vào tần số. Giả sử một đơn vị liều làm gấp đôi tần số trên nền.

1. Hai đơn vị liều nâng tần số trên nền lên bao nhiêu lần?
2. Bốn đơn vị?
3. Đường không có ngưỡng. Hãy giải thích điều đó nghĩa là gì cho một người đang chọn giữa một liều nhỏ và không có liều.
:::

::: exercise exr:g1-11-expected-count {level=2 kind=computation}
Một gene đột biến ở tần số $1 \times 10^{-5}$ trên mỗi gene mỗi thế hệ.

1. Trong một mẫu 500,000 bản sao của gene, bạn trông đợi bao nhiêu cá thể đột biến mới trong một thế hệ?
2. Trong một mẫu 2,000,000 bản sao?
3. Một gene thứ hai, dài gấp mười lần, đột biến thường gấp mười lần. Tần số của nó là bao nhiêu, và bạn sẽ trông đợi bao nhiêu cá thể đột biến trong số 500,000 bản sao?
:::

::: exercise exr:g1-11-fathers-age {level=2 kind=computation}
Số đột biến điểm mới ở một đứa trẻ dâng khoảng hai cho mỗi năm thêm vào tuổi của cha.

1. Một người đàn ông có một con lúc 22 và một con khác lúc 37. Bạn trông đợi khoảng bao nhiêu đột biến mới nhiều hơn ở con thứ hai, chỉ từ tuổi của ông?
2. Nếu con của một người cha 20 tuổi mang khoảng 40 đột biến mới, thì bạn sẽ trông đợi khoảng bao nhiêu cho con của một người cha 36 tuổi?
3. Tuổi của mẹ thêm vào con số ít hơn nhiều, khoảng một phần tư cho mỗi năm [@jonsson2017]. Hãy nói vì sao, dùng cách trứng và tinh trùng được tạo ra. Rồi nói vì sao lỗi sao chép không thể là nguyên nhân của sự dâng nhỏ còn lại.
:::

::: exercise exr:g1-11-dose-table {level=2 kind=data}
Một dòng ruồi được cho các liều tia X dâng dần và tần số của một đột biến nhất định được đo. Tần số nền, ở liều không, là 2 trên 100,000.

| Liều (đơn vị) | Đột biến trên 100,000 |
| --- | --- |
| 0 | 2 |
| 1 | 5 |
| 2 | 8 |
| 3 | 11 |

1. Trừ nền khỏi mỗi hàng để được phần cảm ứng. Phần cảm ứng có tỉ lệ với liều không?
2. Hãy ước lượng tần số cảm ứng thêm vào trên mỗi đơn vị liều.
3. Đường có cho thấy một ngưỡng, một liều dưới đó không đột biến nào được cảm ứng, không? Hãy nói bảng cho bạn biết điều đó ra sao.
:::

::: exercise exr:g1-11-design-fluctuation {level=2 kind=context}
Bạn ngờ rằng một vi khuẩn chỉ có đề kháng với một thuốc sau khi gặp nó, không phải trước đó.

1. Hãy mô tả, đại lược, thí nghiệm dao động sẽ quyết định điều này.
2. Hãy phát biểu độ tản mát của các số đề kháng qua nhiều mẻ cấy song song nên trông ra sao dưới mỗi trong hai ý tưởng.
3. Luria và Delbrück tìm thấy độ tản mát nào, và nó cho thấy gì?
:::

::: exercise exr:g1-11-design-screen {level=3 kind=context}
Bạn muốn tìm các gene một con ruồi giấm cần để tạo một cánh bình thường.

1. Hãy mô tả một sàng lọc di truyền sẽ thu các con ruồi với cánh lỗi, nói tác nhân gây đột biến vào ở đâu và bạn tìm cái gì.
2. Vì sao sàng lọc cần một tác nhân gây đột biến, thay vì tìm kiếm các con ruồi không xử lí?
3. Một phòng thí nghiệm thứ hai muốn các gene cần cho màu mắt bình thường thay vì. Điều gì đổi trong phương pháp, và điều gì giữ nguyên?
:::

::: exercise exr:g1-11-indirect-rate {level=3 kind=derivation}
Một tình trạng trội có hại đủ mức để người bị ảnh hưởng không có con, nên mọi ca là một đột biến mới. Trong một thị trấn lớn, 12 trẻ với tình trạng ấy sinh ra trong số 300,000 ca sinh trong một năm.

1. Hãy ước lượng tần số đột biến cho gene này, trên mỗi gene mỗi thế hệ. Nhớ mỗi em bé có hai bản sao của gene có thể đã đột biến.
2. Hãy giải thích vì sao một tình trạng ngăn sinh sản vẫn có thể xuất hiện ở mỗi thế hệ ở một tần số ổn định.
3. Vì sao phép đếm gián tiếp này cho một tần số thuận, chứ không phải một tần số nghịch?
:::

::: exercise exr:g1-11-why-father {level=3 kind=derivation}
Tinh trùng đến từ một dòng tế bào cứ phân chia suốt đời một người đàn ông; trứng của một phụ nữ được tạo một lần, sớm, rồi chờ.

1. Hãy giải thích vì sao nhiều lần phân chia tế bào hơn nghĩa là nhiều đột biến mới được truyền đi hơn.
2. Giả sử lỗi sao chép là nguyên nhân duy nhất của đột biến mới. Hãy tiên đoán số đột biến mới từ người cha nên thay đổi ra sao theo tuổi của ông, và số từ người mẹ nên thay đổi ra sao theo tuổi của bà.
3. Kong và các cộng sự tìm thấy khoảng hai đột biến nữa cho mỗi năm tuổi của cha. Một nghiên cứu lớn hơn tìm thấy khoảng 1,51 đột biến nữa cho mỗi năm tuổi của cha và 0,37 cho mỗi năm tuổi của mẹ [@jonsson2017]. Hãy nói bức tranh phân chia tế bào giải thích phần nào của các kết quả này, phần nào thì không, và điều gì sẽ cần để lật đổ nó.
:::
