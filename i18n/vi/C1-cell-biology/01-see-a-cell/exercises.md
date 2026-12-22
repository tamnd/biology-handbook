---
title: Bài tập
source: content/C1-cell-biology/01-see-a-cell/exercises.md
source_hash: be6be9bb
translator: agent:vi-c1-01
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy cho độ dài kèm đơn vị, và với mỗi kết quả hãy tự hỏi: một kính hiển vi thật có làm được điều này không?

::: exercise exr:seller-claim {level=1 kind=context}
Một cửa hàng bán một kính hiển vi với dòng chữ "độ phóng đại 2000 lần" in lớn và không nói gì về độ phân giải. Hãy viết một câu hỏi bạn sẽ hỏi người bán trước khi mua, và nói trong một câu vì sao câu hỏi đó quan trọng hơn con số 2000.
:::

::: exercise exr:hooke-size {level=1 kind=computation}
Hooke tính rằng khoảng 1,000 tế bào bần của ông nằm dọc một inch (\qty{25}{mm}).

1. Một tế bào rộng bao nhiêu, tính theo micrômét?
2. Ông đưa ra 1,259,712,000 tế bào trong một inch khối. Hãy chỉ ra rằng con số này xấp xỉ $1000^3$, và nói bằng lời vì sao lập phương của 1,000 lại lớn đến thế.
:::

::: exercise exr:in-order {level=1 kind=context}
Hãy sắp các mốc sau theo thứ tự chúng xảy ra, và cho biết thế kỷ của mỗi mốc: Virchow nói mọi tế bào đến từ một tế bào; Hooke đặt tên cho tế bào; Leeuwenhoek thấy những con vật nhỏ; Schwann nói động vật được tạo nên từ tế bào. Mốc nào đã sửa một sai lầm trong các mốc kia?
:::

::: exercise exr:simple-or-compound {level=1 kind=context}
Kính hiển vi của Hooke có hai thấu kính thẳng hàng; kính của Leeuwenhoek có một hạt thuỷ tinh nhỏ. Năm 1677 cái một thấu kính cho thấy những vật nhỏ hơn. Hãy nêu loại của mỗi kính hiển vi, và nói vì sao cái đơn giản hơn lại thắng vào thời đó.
:::

::: exercise exr:which-tool-each {level=1 kind=context}
Với mỗi nhiệm vụ, hãy nêu công cụ đúng: mắt thường, kính hiển vi quang học hoặc kính hiển vi điện tử.

1. Xem một *Paramecium* bơi qua một giọt nước.
2. Thấy một quả trứng ếch từ bên kia phòng.
3. Đếm các lớp bên trong một ti thể.
4. Kiểm tra xem một giọt nước có chứa tế bào bơi nào không.
:::

::: exercise exr:blue-vs-green {level=2 kind=computation}
Dùng @law:abbe với một vật kính có $\mathrm{NA} = 1.4$.

1. Tìm khoảng cách nhỏ nhất phân giải được với ánh sáng lục, \qty{550}{nm}.
2. Tìm nó với ánh sáng lam, \qty{450}{nm}.
3. Ánh sáng nào cho hình ảnh sắc nét hơn, và $d$ nhỏ hơn bao nhiêu lần?
:::

::: exercise exr:two-bacteria {level=2 kind=computation}
Hai vi khuẩn nhỏ nằm cách nhau \qty{0.15}{\micro m}, từ tâm đến tâm.

1. Kính hiển vi quang học tốt nhất có thể cho thấy chúng thành hai, hay thành một? Dùng giới hạn của @ex:green-limit.
2. Bạn cần gì để thấy chúng thành hai?
3. Vẫn hai vi khuẩn đó, mỗi con dài \qty{1}{\micro m}. Kính hiển vi quang học có thể cho thấy mỗi con là một que chứ không phải một chấm không?
:::

::: exercise exr:faster-electrons {level=2 kind=derivation}
Sóng của một electron là $\lambda = h/\sqrt{2 m_\mathrm{e} e V}$ (@est:electron-wave), nên $\lambda$ giảm theo $1/\sqrt{V}$.

1. Một kính hiển vi điện tử được đổi từ \qty{100}{kV} sang \qty{400}{kV}. Sóng ngắn đi bao nhiêu lần?
2. Sóng trước đó khoảng \qty{4}{pm}. Bây giờ nó là bao nhiêu?
3. Độ phân giải của kính hiển vi hầu như không cải thiện theo cùng hệ số đó. Vì sao không? (Hãy nhìn lại điều gì đặt ra giới hạn thực sự.)
:::

::: exercise exr:dead-and-dried {level=2 kind=context}
Một người bạn nói: "Hãy đặt một tế bào má sống thẳng vào kính hiển vi điện tử và xem nó ở cự ly gần." Hãy đưa ra hai lý do từ @sec:seeing-the-very-small vì sao điều này không thể được, và nói người bạn ấy có thể làm gì với một kính hiển vi quang học thay vào đó.
:::

::: exercise exr:scale-from-photo {level=2 kind=data}
Bạn chụp ảnh thước đo in sẵn và một tế bào ở cùng độ phóng. Trong một milimét của thước, bạn đếm được 1,500 điểm ảnh. Tế bào dài 90 điểm ảnh.

1. Một điểm ảnh là bao nhiêu micrômét?
2. Tế bào dài bao nhiêu?
3. Bạn đo hai đầu tế bào với sai số trong vòng 5 điểm ảnh ở mỗi đầu. Hãy viết độ dài kèm độ bất định của nó, và nói đó là bao nhiêu phần của độ dài.
:::

::: exercise exr:count-your-cells {level=2 kind=estimation}
Một người trưởng thành có khoảng 30 nghìn tỉ tế bào, hơn kém một chút. Một *Paramecium* đơn lẻ là một tế bào.

1. Khoảng bao nhiêu tế bào *Paramecium*, đặt nối đầu nhau, sẽ trải hết móng tay cái của bạn (\qty{10}{mm})? Lấy một tế bào dài \qty{0.2}{mm}.
2. Vì sao hợp lý khi gọi cả người lẫn *Paramecium* là "được tạo nên từ tế bào", dù một bên là một đám đông còn bên kia chỉ có một mình?
:::

::: exercise exr:merge-point {level=3 kind=computation sim=resolve}
Mở mô phỏng `resolve`.

1. Đặt ánh sáng lục (\qty{550}{nm}) và $\mathrm{NA} = 1.4$. Đưa hai chấm lại gần nhau cho tới khi bạn vừa không còn thấy hai chấm nữa. Đọc khoảng cách. Nó gần với $\lambda/(2\,\mathrm{NA})$ đến mức nào?
2. Tăng độ phóng đại lên hết cỡ, với hai chấm ở khoảng cách đó. Hai chấm có trở lại không? Nói điều này cho thấy gì.
3. Đổi sang ánh sáng lam và làm lại phần 1. Việc gộp lại xảy ra ở khoảng cách nhỏ hơn hay lớn hơn?
:::

::: exercise exr:pond-month {level=3 kind=context}
Hãy lên kế hoạch cho bước "tiếp theo" của @lab:first-look: giữ một lọ nước xanh trên bệ cửa sổ và làm một lam kính mỗi tuần trong một tháng. Nói bạn sẽ ghi lại gì mỗi tuần, bạn sẽ giữ các lam kính so sánh được với nhau ra sao, và bạn mong tìm thấy thay đổi gì. Hãy nêu một điều có thể đánh lừa bạn thấy một thay đổi vốn không có ở đó.
:::

::: exercise exr:from-the-water {level=3 kind=context}
Trong một thời gian dài, người ta tin rằng những con vật nhỏ tự hình thành trong một lọ nước dùng. Hãy lên kế hoạch một thí nghiệm, an toàn để làm ở nhà với nước đun sôi trong hai lọ có nắp, có thể kiểm tra xem những thứ bơi trong nước ao đến từ chính nước, hay từ những tế bào đã có sẵn trong đó hoặc trôi vào từ không khí. Nói mỗi ý tưởng dự đoán điều gì, đối chứng của bạn là gì, và kết quả nào sẽ khiến bạn từ bỏ mỗi ý tưởng. Đừng nếm hay uống bất cứ thứ gì trong thí nghiệm này.
:::
