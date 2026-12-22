---
title: Bài tập
source: content/C1-cell-biology/16-many-kinds-of-cells/exercises.md
source_hash: f9618fca
translator: agent:vi-c1-16
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Viết các số kèm đơn vị của chúng, và hỏi ở mỗi kết quả: điều này có thể đúng với một cơ thể sống không?

::: exercise exr:friend-stem-cells {level=1 kind=context}
Một người bạn nói: "Một tế bào gốc có thể biến thành bất kỳ loại tế bào nào trong cơ thể bạn." Trả lời trong ba câu. Nói cái gì đúng về điều này, gọi tên loại tế bào gốc duy nhất mà điều đó đúng, và gọi tên một tế bào gốc mà điều đó không đúng.
:::

::: exercise exr:same-genes {level=1 kind=context}
Trong mỗi câu một dòng, trả lời một bạn cùng lớp hỏi: "Nếu các tế bào thần kinh và các tế bào da của tôi đến từ cùng một trứng và giữ cùng một DNA, vì sao chúng không như nhau?" Rồi nói bạn sẽ chỉ ra thí nghiệm duy nhất nào làm bằng chứng rằng chúng quả thật giữ cùng một DNA.
:::

::: exercise exr:rank-potency {level=1 kind=context}
Sắp các tế bào này theo thứ tự tiềm năng, rộng nhất trước, và gọi tên bậc của mỗi tế bào: một tế bào gốc máu, một trứng đã thụ tinh, một tế bào từ bên trong một phôi sớm, một tế bào gốc của da chỉ tạo tế bào da.
:::

::: exercise exr:doublings {level=1 kind=computation}
Một tế bào máu đã gắn phân chia một ngày một lần và gấp đôi mỗi lần.

1. Sau bao nhiêu ngày thì một tế bào như vậy là hơn 1.000 tế bào?
2. Sau bao nhiêu ngày thì nó là hơn một triệu?
3. Điều này nói gì về việc làm sao một tế bào gốc chỉ phân chia một năm một lần lại có thể giữ một nhà máy hàng triệu chạy đều?
:::

::: exercise exr:per-year {level=1 kind=data}
Mở bộ dữ liệu `blood-lineage`, hoặc dùng @fig:c1-16-division-rate.

1. Đổi mỗi thời gian giữa các lần phân chia thành số lần phân chia mỗi năm, bằng cách chia 52 cho số tuần.
2. Viết bốn con vật theo thứ tự, nhiều lần phân chia mỗi năm nhất trước.
3. Trong một câu, nói nhịp đó đi cùng kích thước và tuổi thọ của con vật như thế nào.
:::

::: exercise exr:red-cells {level=2 kind=estimation}
Cơ thể thay khoảng \qty{3.3e11}{} tế bào một ngày, và khoảng chín trong mười là tế bào máu [@sender2021]. Một cơ thể giữ khoảng \qty{3.0e13}{} tế bào, trong đó khoảng 84 phần trăm là hồng cầu [@sender2016].

1. Cơ thể tạo bao nhiêu tế bào máu mỗi giây?
2. Tính xem cơ thể giữ bao nhiêu hồng cầu. Rồi, lấy tất cả các tế bào máu được thay là hồng cầu và lấy số hồng cầu là ổn định, ước tính một hồng cầu sống bao lâu, tính bằng ngày.
3. Gọi tên một lý do khiến ước tính tuổi thọ của bạn chỉ là thô.
:::

::: exercise exr:renewal-pool {level=2 kind=derivation}
Dùng @prop:renewal-balance. Một kho dự trữ bắt đầu với $N_0$ tế bào gốc. Mỗi vòng, mỗi tế bào gốc phân chia, và mỗi tế bào con giữ nguyên là tế bào gốc với xác suất $p$.

1. Viết số trung bình tế bào gốc sau một vòng, sau hai vòng và sau $k$ vòng.
2. Với $p = 0.5$, $p = 0.6$ và $p = 0.4$, nói chuyện gì xảy ra với kho dự trữ qua nhiều vòng.
3. Cơ thể giữ $p$ gần $0.5$. Phần nào của @sec:stem-cells giải thích cách nó làm vậy, mà không tế bào nào phải đếm cái gì?
:::

::: exercise exr:amplify-steps {level=2 kind=computation}
Một tế bào gốc máu gửi đi một tế bào con đã gắn. Tế bào con đó và các tế bào con của nó phân chia mỗi ngày, gấp đôi mỗi lần, trong 12 ngày, rồi tất cả dừng và trưởng thành.

1. Bao nhiêu tế bào trưởng thành đến từ một tế bào con đã gắn?
2. Nếu tế bào gốc gửi đi một tế bào con như vậy mỗi ngày, nó cho ra khoảng bao nhiêu tế bào trưởng thành mỗi ngày một khi đường ống đã đầy?
3. Vì sao cơ thể dùng kế hoạch này, một gốc chậm và các tế bào con nhanh, thay vì một tế bào gốc nhanh?
:::

::: exercise exr:niche-test {level=2 kind=context}
Bạn nghĩ một tế bào gốc mô giữ nguyên là tế bào gốc chỉ nhờ các tín hiệu từ ổ của nó. Lập một thí nghiệm để kiểm tra điều này. Nói bạn sẽ làm gì với tế bào gốc hoặc ổ của nó, bạn sẽ đo gì, kết quả nào ủng hộ ý của bạn, và kết quả nào làm bạn từ bỏ nó.
:::

::: exercise exr:pool-drift {level=2 kind=data}
@fig:c1-16-exr-pool cho thấy kích thước của một kho dự trữ tế bào gốc qua 20 vòng phân chia, với ba giá trị bịa ra của $p$.

1. Đường nào có $p$ trên một phần hai, đường nào dưới, và đường nào ở một phần hai? Nói bạn nhận ra bằng cách nào.
2. Một đường lang thang lên xuống nhưng không lao đi hay chết. Vì sao một kho dự trữ ở $p = 0.5$ vẫn có thể lang thang, dù số trung bình của nó giữ nguyên?
3. Từ hình, giá trị nào của $p$ sẽ làm cạn tế bào gốc trong tuỷ trước nhất?
:::

::: figure fig:c1-16-exr-pool {fig=c1-16-exr-pool width=0.65 alt="Một đồ thị với số vòng phân chia từ 0 đến 20 theo chiều ngang, và số tế bào gốc từ 0 đến 300 theo chiều dọc. Ba đường bắt đầu cùng nhau ở 100. Một đường tăng đều lên khoảng 280. Một đường giảm xuống gần 0 vào vòng 18. Một đường lang thang quanh 100 không có xu hướng rõ."}
Kích thước của một kho dự trữ tế bào gốc qua 20 vòng, với ba giá trị của $p$, từ các số bịa ra cho @exr:pool-drift.
:::

::: exercise exr:why-slow {level=2 kind=context}
Một tế bào gốc máu phân chia khoảng một năm một lần, chậm hơn nhiều so với các tế bào con đã gắn của nó. Đưa ra hai lý do từ chương vì sao một cơ thể có thể giữ các tế bào gốc của nó phân chia chậm. Với một trong hai lý do, nói chương nào của quyển này giải thích mối nguy mà phân chia nhanh mang lại.
:::

::: exercise exr:lifetime {level=3 kind=data}
Mở `blood-lineage`. Một con chuột sống khoảng 3 năm và một con người khoảng 80.

1. Tính số lần phân chia của tế bào gốc máu trong cả một đời cho chuột và cho người.
2. So sánh hai số. Chúng có gần nhau hơn các nhịp mỗi năm không? Bài báo gợi ý số trong một đời là xấp xỉ như nhau ở các động vật có vú. Kết quả của bạn có khớp không?
3. Bảng chỉ có bốn con vật, và mọi giá trị đến từ một mô hình. Nói bạn cần đo gì, và ở bao nhiêu loài, để kiểm tra gợi ý cho đúng cách.
:::

::: exercise exr:ips-check {level=3 kind=context}
Một phòng thí nghiệm tạo tế bào gốc vạn năng cảm ứng từ một tế bào da của một người (@ev:ips) và tuyên bố chúng khớp với tế bào gốc phôi. Lập các phép thử bạn sẽ yêu cầu trước khi tin tuyên bố đó. Nói "vạn năng" nghĩa là gì về cái các tế bào có thể tạo ra, bạn sẽ thử nó ra sao, và một cách mà một tế bào cảm ứng vẫn có thể khác một tế bào phôi.
:::

::: exercise exr:one-way-street {level=3 kind=context}
Trước năm 2006 nhiều nhà sinh học cho rằng sự biệt hoá là một con đường một chiều. Hai phát hiện đã gieo mối ngờ: con ếch của Gurdon năm 1962 (@ev:gurdon) và các đoạn cắt thực vật mà ai cũng nuôi được (@lab:cutting). Giải thích vì sao mỗi phát hiện khó dung hoà với một con đường một chiều nghiêm ngặt, và vì sao các tế bào gốc cảm ứng của @sec:making-a-stem-cell đã giải quyết vấn đề. Nói cả ba điều có gì chung về nơi một tế bào lưu loại của nó.
:::
