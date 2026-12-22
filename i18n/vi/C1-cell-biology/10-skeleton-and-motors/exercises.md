---
title: Bài tập
source: content/C1-cell-biology/10-skeleton-and-motors/exercises.md
source_hash: 65cb94f2
translator: agent:vi-2027-01
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy viết các con số cùng đơn vị của chúng, và hỏi về mỗi kết quả: điều này có thể đúng với một tế bào sống không?

::: exercise exr:three-widths {level=1 kind=computation}
Ba loại sợi rộng khoảng \qty{7}{nm}, \qty{10}{nm} và \qty{25}{nm}.

1. Hãy viết mỗi bề rộng theo micrômét.
2. Một kính hiển vi quang học không phân biệt được hai vật gần nhau hơn khoảng \qty{0.2}{\micro m}. Nó có thể cho thấy bề rộng của sợi nào trong ba loại không? Hãy nói tại sao khung xương tế bào không được vẽ ra cho tới khi có kính hiển vi điện tử.
3. Loại sợi nào là loại rỗng, và bao nhiêu hàng tubulin làm nên thành của nó?
:::

::: exercise exr:match-the-thread {level=1 kind=context}
Hãy ghép mỗi loại sợi với việc của nó, và cho lý do từ cách nó được dựng.

1. Nó là một ống rỗng cứng chạy qua cả tế bào như một đường ray thẳng.
2. Nó là một dây mảnh được dựng và phá trong vài giây và thúc đẩy chuyển động ở mép.
3. Nó là một dây thừng dẻo gần như không thể xé và giữ một tế bào da lại với nhau.
:::

::: exercise exr:kinesin-steps {level=1 kind=computation}
*Kinesin* bước \qty{8}{nm} và di chuyển ở khoảng \qty{1}{\micro m/s}.

1. Trong một giây nó bước bao nhiêu bước?
2. \qty{20}{\micro m}, bề rộng của một tế bào thường, là bao nhiêu bước *kinesin*?
3. Động cơ phải đốt vài phân tử ATP cho mỗi bước. Một chuyến băng qua tế bào tốn khoảng bao nhiêu bước, và do đó bao nhiêu nhiên liệu?
:::

::: exercise exr:read-steps {level=1 kind=data}
@fig:c1-10-exr-step-trace cho thấy vị trí của một hạt bị một động cơ đơn lẻ kéo, theo thời gian. Các con số được bịa ra cho bài này.

1. Hãy đọc chiều cao của một nhịp lên. Bước lớn chừng nào?
2. Hãy đếm các bước trong 2 giây đầu. Tốc độ trung bình trong khoảng thời gian đó là bao nhiêu?
3. Các nhịp bằng giữa các lần lên không dài bằng nhau cả. Động cơ đang chờ gì?
:::

::: figure fig:c1-10-exr-step-trace {fig=c1-10-exr-step-trace width=0.65 alt="Một biểu đồ vị trí theo nanômét so với thời gian theo giây. Đường leo lên thành một cầu thang gồm các nhịp lên bằng nhau 8 nanômét, nối với nhau bằng các nhịp bằng phẳng dài khác nhau. Trong 2 giây đầu có 6 nhịp lên."}
Cầu thang của một động cơ đơn lẻ, cho @exr:read-steps. Mỗi nhịp lên là một bước.
:::

::: exercise exr:tracks-cut {level=1 kind=context}
Một loại thuốc tháo rời các vi ống của một tế bào thần kinh. Nó không động tới khuếch tán, và nó tới được mọi tế bào thần kinh. *axon* tới bàn chân dài khoảng một mét; một tế bào thần kinh trong não có các cánh tay dài một phần nhỏ của một milimét. Tế bào nào gặp rắc rối trước, và phần nào của mỗi tế bào? Hãy cho lý do của bạn.
:::

::: exercise exr:crossover {level=2 kind=derivation}
Một động cơ thắng khuếch tán vượt quá quãng đường $L = 2D/v$, từ @eq:crossover. Hãy lấy một động cơ ở $v = \qty{1}{\micro m/s}$.

1. Hãy tìm $L$ cho một protein lỏng lẻo với $D = \qty{10}{\micro m^2/s}$.
2. Hãy tìm $L$ cho một túi lớn với $D = \qty{0.01}{\micro m^2/s}$.
3. Một tế bào thường rộng \qty{20}{\micro m}. Với cái nào trong hai thứ tế bào cần một động cơ, và với cái nào khuếch tán là đủ? Hãy nói tại sao một túi nặng có $D$ nhỏ như vậy.
:::

::: exercise exr:two-steps {level=2 kind=computation}
*Kinesin* bước \qty{8}{nm} trên một vi ống. *Myosin* V bước \qty{36}{nm} trên actin.

1. Để chở một kiện hàng đi \qty{1}{\micro m}, mỗi động cơ bước bao nhiêu bước?
2. *Myosin* V có hai đầu và đi tay nọ qua tay kia. Hãy giải thích tại sao điều này cho nó bước nhiều bước mà không rơi ra.
3. Tại sao một động cơ không thể chỉ bước một bước khổng lồ \qty{1}{\micro m} thay cho nhiều bước nhỏ? Hãy nghĩ về cái gì định kích thước của một bước.
:::

::: exercise exr:how-many-motors {level=2 kind=estimation}
Một *kinesin* đơn lẻ khựng lại ở một lực kéo khoảng \qty{5.5}{pN}. Giả sử một túi lớn cần một lực kéo đều \qty{20}{pN} để di chuyển qua tế bào chất đông đúc.

1. Ít nhất bao nhiêu *kinesin* phải chia nhau tải?
2. Trong đời sống một tế bào thường đặt nhiều động cơ hơn con số ít nhất này. Hãy cho một lý do tại sao một biên an toàn lại giúp ích.
3. Khi tải trên một động cơ tăng, tốc độ của nó giảm. Điều này nói gì về việc một túi di chuyển nhanh thế nào khi nó được kéo bởi vừa đủ động cơ?
:::

::: exercise exr:warm-stream {level=2 kind=context}
"Dòng chảy có nhanh hơn khi tế bào ấm không?" Hãy lập kế hoạch cho phép thử với cây rong của @lab:streaming. Hãy nói bạn thay đổi gì, giữ nguyên gì, đo bao nhiêu tế bào và lá, và đối chứng của bạn là gì. Hãy nói bạn sẽ thấy gì nếu câu trả lời là có, và gì nếu câu trả lời là không.
:::

::: exercise exr:marked-line {level=2 kind=data}
Trong @ev:keratocyte-treadmill một vạch actin được đánh dấu được bật lên cắt ngang qua một tế bào đang bò.

1. Vạch gần như nằm yên trên mặt đất trong khi mép tế bào rời xa nó. Điều này cho bạn biết gì về nơi actin mới được thêm vào?
2. Hãy vẽ điều vạch sẽ làm trong ba giây nếu, thay vào đó, tế bào mang cả mạng actin của nó theo mình như một chiếc bè.
3. Tốc độ mà phần trước tiến tới khớp với tốc độ mà actin mới được thêm vào ở đó. Tại sao điều này nối tốc độ bò với việc dựng sợi?
:::

::: exercise exr:whole-axon {level=3 kind=computation}
Một protein được làm ra trong thân của một tế bào thần kinh và cần ở chóp của *axon* của nó, cách \qty{1}{m}. Hệ số khuếch tán của nó là \qty{10}{\micro m^2/s}.

1. Khuếch tán sẽ mất bao lâu? Hãy cho câu trả lời theo năm.
2. Một động cơ chở nó ở \qty{1}{\micro m/s}. Việc đó mất bao lâu, theo ngày?
3. Vận chuyển nhanh thường được dẫn là tới \qty{400}{mm} mỗi ngày. Đó là tốc độ bao nhiêu micrômét mỗi giây? Hãy so sánh nó với \qty{1}{\micro m/s} ở trên, và nói tại sao hai con số khác nhau.
:::

::: exercise exr:which-way {level=3 kind=context}
Bạn đã tinh chế một loại động cơ, và bạn muốn tìm xem nó đi theo chiều nào dọc theo một vi ống. Bạn có thể nuôi các vi ống trong một đĩa và đánh dấu đầu cộng mọc nhanh của chúng bằng một nhãn sáng. Bạn có thể quan sát các động cơ đơn lẻ di chuyển.

1. Hãy thiết kế thí nghiệm. Hãy nói bạn sẽ quan sát gì, và kết quả nào sẽ cho bạn biết động cơ đi về phía đầu cộng, và kết quả nào về phía đầu trừ.
2. *Kinesin* đi một chiều và *dynein* chiều kia. Tại sao việc có một động cơ cho mỗi chiều lại hữu ích cho một tế bào?
3. Đối chứng nào cho bạn biết điều bạn thấy là một bước đi chứ không phải một sự trôi trong chất lỏng?
:::

::: exercise exr:gradient-not-pull {level=3 kind=context}
Một người bạn cho rằng gradient của vi khuẩn kéo bạch cầu vào, theo cách một nam châm kéo một cái ghim.

1. Hãy cho hai lý do từ chương này tại sao một cú kéo không thể là câu trả lời.
2. Hãy thiết kế một thí nghiệm với một gradient tạo ra trong một đĩa, có thể phân biệt một cú kéo với một tế bào tự đẩy mình. Hãy nói mỗi ý dự đoán gì, ví dụ khi bạn tắt gradient, hay thêm một loại thuốc tháo rời actin.
3. Kết quả nào sẽ làm bạn từ bỏ ý về cú kéo?
:::
