---
title: Một trứng, nhiều tế bào
source: content/C1-cell-biology/16-many-kinds-of-cells/01-one-egg-many-cells.md
source_hash: ee3d3f46
translator: agent:vi-c1-16
reviewed_by: ""
---

Một trứng người đã thụ tinh là một tế bào, rộng khoảng \qty{120}{\micro m}: lớn, so với các tế bào khác, và tròn. Trong vòng một ngày nó phân chia, và hai tế bào con lại phân chia. Trong một thời gian, khối tế bào chỉ tăng về số lượng. Rồi, từng bước, các tế bào bắt đầu khác nhau. Một số trở thành da, một số trở thành ruột, một số trở thành khởi đầu của một bộ não. Đến khi sinh ra, cơ thể đã có đủ mọi loại tế bào của nó, và nó tiếp tục tạo ra chúng suốt đời.

Có bao nhiêu loại? Một bản đếm cẩn thận cơ thể người trưởng thành, theo hình dạng và theo việc làm, tìm thấy 411 [@vickaryous2006]. Trong số này, 145 loại là tế bào thần kinh, được phân biệt theo chỗ chúng nằm và cách chúng nối dây. Bản đếm không chắc: sách cũ nói khoảng 200, còn các phương pháp mới đọc xem một tế bào dùng những gene nào thì cho số lớn hơn, vì chúng tách một loại thành vài loại. Không có một cách đếm đúng duy nhất, cũng như không có một cách đếm đúng duy nhất cho các loại dụng cụ trong một xưởng. Cái chắc chắn là bậc độ lớn của câu trả lời. Nó là hàng trăm, không phải ba và không phải một triệu.

::: figure fig:c1-16-fate-tree {fig=c1-16-fate-tree width=0.95 alt="Một cây bắt đầu ở một trứng duy nhất bên trái. Những lần tách đầu tiên tạo một khối tế bào thường. Rồi các nhánh dẫn đến ba nhóm lớn ghi nhãn là ba lá phôi. Mỗi nhóm lại phân nhánh thành các mô, và các đầu nhánh là những tế bào được vẽ: một tế bào thần kinh, một tế bào cơ, một tế bào ruột, một hồng cầu, một tế bào da. Các nhánh mảnh dần và các tế bào chuyên hơn từ trái sang phải."}
Từ một trứng đến nhiều loại tế bào. Các tế bào sớm giữ nguyên các lựa chọn của chúng. Khi các nhánh phân ra, mỗi tế bào gắn vào một con đường hẹp hơn, cho đến khi đầu nhánh là một loại tế bào với một việc. Cây này là một bản phác: cây thật có hàng trăm đầu nhánh.
:::

::: definition def:cell-type (Một loại tế bào)
Một **loại tế bào** là một tập hợp tế bào cùng chung một hình dạng và một việc, chẳng hạn hồng cầu hay các tế bào que của mắt. Các tế bào cùng một loại không nhất thiết giống nhau ở mọi mặt, nhưng chúng làm cùng một việc và trông rất giống nhau dưới kính hiển vi.
:::

Bước chuyển từ một tế bào sớm còn trơn sang một tế bào có việc làm là **sự biệt hoá**. Một tế bào đã biệt hoá là tế bào đã chuyên: nó đã dựng các phần cần cho một việc của nó và để các phần khác rụng đi. Một hồng cầu chứa đầy chất mang oxygen là haemoglobin và, ở động vật có vú, đẩy nhân của nó ra ngoài. Một tế bào cơ chứa đầy những sợi kéo nó ngắn lại. Một tế bào ruột mọc một bàn chải gồm những ngón mảnh để hút thức ăn. Không tế bào nào trong số này làm được việc của tế bào khác. Trứng có thể trở thành bất kỳ tế bào nào trong số đó. Mỗi tế bào trong số đó chỉ có thể trở thành chính nó.

::: example ex:how-many-divisions (Từ một trứng đến bao nhiêu lần phân chia?)
Một người đàn ông trưởng thành có khoảng \qty{3.6e13}{} tế bào [@hatton2023]. Nếu mỗi tế bào phân chia làm hai mỗi lần, có bao nhiêu vòng phân chia nằm giữa trứng và cơ thể đã lớn? Ta cần số $n$ với $2^n = \qty{3.6e13}{}$. Lấy logarit cơ số hai:
$$ n = \log_2(\qty{3.6e13}{}) = \frac{\ln(3.6\times10^{13})}{\ln 2} \approx 45. $$
Vậy khoảng 45 lần gấp đôi là đủ, nếu không tế bào nào từng chết. Đó là một số nhỏ cho một cơ thể lớn đến vậy. Nó cũng giấu đi sự thật, vì các tế bào có chết và được thay suốt đời, và vì các lần gấp đôi không đồng bước. Điều rút ra vẫn đứng: vài chục lần phân chia biến một tế bào thành vài chục ngàn tỷ.
:::

Câu đố nay đã sắc nét. Phân chia sao chép DNA nguyên vẹn (Chương 13), nên tế bào da và tế bào não giữ cùng những gene. Nếu các gene là như nhau, cái gì làm các tế bào khác nhau? @sec:the-same-dna-read-differently trả lời câu này. Lúc này, hãy nhớ hai sự việc của phần này. Một trứng tạo ra hàng trăm loại tế bào. Nó làm vậy bằng sự biệt hoá, từng tế bào một, khi cơ thể được dựng nên.

::: principle prin:one-genome-many-types (Một bộ gene, nhiều loại tế bào) {scope="the cells of one animal or plant body"}
Mọi tế bào của một cơ thể đều đến từ một trứng đã thụ tinh bằng phân chia, nên mang cùng một DNA. Chúng khác nhau vì chúng biệt hoá: mỗi loại dựng và dùng một phần khác nhau của cùng một bộ gene. Số loại trong một cơ thể người ở mức hàng trăm.
:::

::: check chk:c1-16-same-or-different
Một tế bào da và một bạch cầu nằm cạnh nhau trong một ngón tay bị cắt. Chúng giữ cùng những gene, hay những gene khác nhau? Nêu lý do từ phần này, trong một câu.
:::

::: check chk:c1-16-count-types
Một người đọc thấy rằng cơ thể có "37 ngàn tỷ tế bào và 200 loại" và nói hai số này gần nhau, nên hầu hết các loại đều hiếm. Người đó đã nhầm lẫn điều gì? Nói mỗi số đếm cái gì.
:::
