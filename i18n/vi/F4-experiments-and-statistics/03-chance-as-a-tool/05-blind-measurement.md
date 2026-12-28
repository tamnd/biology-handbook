---
title: Đo mù
source: content/F4-experiments-and-statistics/03-chance-as-a-tool/05-blind-measurement.md
source_hash: 39d5b990
translator: agent:f4-ch03
reviewed_by: ""
---

Bạn đã chia các đơn vị bằng ngẫu nhiên và chia khối nhiễu bạn gọi tên được. Còn lại một sự rối, và nó nằm ở cuối công việc, trong chính phép đọc. Nếu người đo kết quả biết mỗi đơn vị thuộc nhóm nào, một hi vọng vào phép xử lí có thể len vào các con số, kể cả khi người đó định làm công bằng.

Đây không phải chuyện gian lận. Một người đo tử tế, trung thực đọc một chiếc lá sát ranh là xanh hơn một chút khi họ biết nó đã được cho ăn, và nhạt hơn một chút khi họ biết nó không được. Họ làm tròn một huyết áp xuống cho bệnh nhân dùng thuốc mới và lên cho bệnh nhân dùng viên giả, mà không định thế, vì họ mong thuốc giúp ích. Sự mong đợi làm việc đó, không phải ý muốn lừa dối nào. Phòng nó là giữ cho người đo khỏi biết nhóm, để sự mong đợi không có gì để tác động lên. @fig:f4-03-blinding đặt một phép đọc mở cạnh một phép đọc mù.

::: definition def:f4-03-blinding (Làm mù)
**Làm mù** giấu nhóm của một đơn vị khỏi một người có thể lung lay kết quả. Khi đối tượng không biết họ thuộc nhóm nào, nghiên cứu là mù đơn. Khi người cho phép xử lí và đọc kết quả cũng không biết, nghiên cứu là mù đôi.
:::

::: figure fig:f4-03-blinding {fig=f4-03-blinding width=0.85 alt="Hai hàng so sánh một nghiên cứu mở và một nghiên cứu mù. Hàng trên, ghi nhãn mở, cho thấy một người đo nhìn một cây mà chậu ghi cho ăn, với một bong bóng ý nghĩ ghi cây này đã được cho ăn, nên con số người đo viết bị lung lay bởi sự biết nhóm. Hàng dưới, ghi nhãn mù, cho thấy cùng người đo nhìn một cây mà chậu chỉ đánh dấu một số mã, với một bong bóng ý nghĩ ghi chậu bảy, và người đo không thể nói cây thuộc nhóm nào, nên con số được đọc trên điều thấy được và không gì khác. Các ghi chú bên lề ghi nhóm có thể làm lung lay con số cho nghiên cứu mở, và cho nghiên cứu mù ghi giấu nhóm sau một mã, để một hi vọng vào phép xử lí không nhuốm được phép đọc."}
Một phép đọc mở đối lại một phép đọc mù. Trong nghiên cứu mở người đo biết nhóm và một hi vọng vào phép xử lí có thể nhuốm con số. Trong nghiên cứu mù các chậu chỉ mang số mã, nên người đo đọc điều có trên cây và không thể để nhóm lung lay phép đọc.
:::

Làm mù làm việc bằng một mã. Thay vì các nhãn ghi cho ăn và đối chứng, các chậu mang số mã, và một chìa khoá buộc mỗi mã với nhóm của nó được giữ riêng, với một người không làm việc đo. Người đo đọc chậu bảy và chậu ba, viết các con số theo các mã, và chỉ về sau chìa khoá mới được dùng để sắp các con số vào các nhóm. Vì người đo chưa từng thấy các nhóm, phép đọc không thể bị chúng lung lay. Một thử nghiệm thuốc làm điều tương tự với một viên giả, một giả dược, làm trông và nếm giống viên thật, để cả bệnh nhân lẫn y tá đều không phân biệt được chúng.

Mù đơn giữ nhóm khỏi đối tượng. Điều này quan trọng vì một đối tượng biết họ được phép xử lí thật có thể thấy đỡ hơn, cố hơn, hay báo đau ít hơn, do chính sự biết chứ không phải do phép xử lí. Mù đôi giữ nhóm khỏi đối tượng và khỏi những người xử lí và đo. Mù đôi là phòng mạnh hơn, vì nó đóng cả hai cửa cùng lúc, sự mong đợi của đối tượng và của người đo. Nơi một phán đoán của con người đọc kết quả, như trong chấm một phim x-quang hay đếm một hành vi, mù đôi quan trọng chẳng kém gì trong một thử nghiệm thuốc.

::: check chk:f4-03-why-blind
Một người làm vườn đo chiều cao của mỗi cây con bằng một cái thước và biết cây con nào đã được cho ăn. Chiều cao tính bằng xentimét có vẻ khó bịa, thế nhưng làm mù vẫn giúp. Hãy nêu một cách sự biết nhóm của người làm vườn có thể len vào các con số.
:::

Không phải phép đọc nào cũng làm mù được, và không phải phép đọc nào cũng cần. Một cân in ra khối lượng đến miligam để ít chỗ cho hi vọng tác động, dù ngay cả ở đó, việc chọn cây nào để cân, hay số đọc lạ nào để bỏ, cũng có thể bị sự biết nhóm lung lay. Quy tắc là làm mù phép đọc bất cứ khi nào một phán đoán của con người đi vào nó, và giữ chìa khoá riêng cho đến khi các con số đã có. Làm mù, chia khối và phân bổ ngẫu nhiên là ba công cụ của một thiết kế sạch: ngẫu nhiên cho các khác biệt bạn không gọi tên được, khối cho nhiễu bạn gọi được, và làm mù cho phép đọc ở cuối.

::: check chk:f4-03-single-double
Trong một thử nghiệm thuốc giảm đau mới, ai bị giữ khỏi biết nhóm dưới mù đơn, và ai bị giữ khỏi biết nó dưới mù đôi? Hãy nói vì sao mù đôi là phòng mạnh hơn.
:::
