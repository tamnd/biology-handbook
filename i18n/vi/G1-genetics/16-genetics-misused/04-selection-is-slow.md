---
title: Chọn lọc thì chậm
source: content/G1-genetics/16-genetics-misused/04-selection-is-slow.md
source_hash: c21474bf
translator: agent:g1-c1-16
reviewed_by: ""
---

Phần trước đã đếm các bản sao và thấy gần như tất cả chúng đều bị giấu. Giờ hãy biến điều đó thành một tốc độ. Giả sử chương trình hoạt động tốt hết mức có thể: nó tìm ra từng người một lộ ra tính trạng lặn, trong mỗi thế hệ, và ngăn mỗi người trong số họ không bao giờ có con. Không một người bị ảnh hưởng nào để lại con cháu. Tần số allele giảm nhanh đến đâu?

Đây là một câu hỏi của di truyền học quần thể, và Tập E2 tính ra câu trả lời đầy đủ. Ta lấy kết quả và dùng nó; ta không suy lại nó ở đây. Loại bỏ mọi đồng hợp tử lặn trong mỗi thế hệ là áp lực chọn lọc mạnh nhất có thể chống lại allele, một hệ số chọn lọc $s = 1$ theo ngôn ngữ của E2. Dưới áp lực đó, tần số của allele lặn ở thế hệ kế tiếp, $q'$, là
$$ q' = \frac{q}{1 + q}, $$ {#eq:g1-16-recurrence}
trong đó $q$ là tần số của nó bây giờ [@griffiths2020]. Mỗi thế hệ chia cho một số chỉ nhỉnh hơn một chút, nên mỗi thế hệ chỉ ngoạm đi một miếng nhỏ. Khởi từ một tần số $q_0$, số thế hệ cần để đưa nó xuống một tần số thấp hơn $q_t$ tính ra là $1/q_t - 1/q_0$. @fig:g1-16-selection-slow vẽ đồ thị sự giảm xuống.

::: example ex:g1-16-generations (Mất bao lâu để làm một allele hiếm giảm còn một nửa?)
Lấy allele của @sec:most-copies-are-hidden, với $q_0 = 0.01$. Chương trình ngăn mọi người bị ảnh hưởng không có con, thế hệ này qua thế hệ khác. Để giảm tần số còn một nửa, xuống $q_t = 0.005$, mất
$$ \frac{1}{q_t} - \frac{1}{q_0} = \qty{100}{} $$
thế hệ. Với khoảng ba mươi năm cho một thế hệ người, đó là chừng ba nghìn năm. Để đẩy nó xuống một thừa số mười, xuống $q_t = 0.001$, mất
$$ \frac{1}{q_t} - \frac{1}{q_0} = \qty{900}{} $$
thế hệ, gần ba mươi nghìn năm.
:::

Một trăm thế hệ để giảm một allele còn một nửa, và đó là trong trường hợp hoàn hảo, nơi mọi người bị ảnh hưởng đều được tìm ra và không ai từng sinh sản. Không chương trình thực nào tới gần được điều này. Các chương trình thực đã triệt sản một phần những người chúng xét là bị ảnh hưởng, và tác động lên các tính trạng vốn chẳng phải những kiểu lặn đơn lẻ chút nào. Hơn nữa, @eq:g1-16-recurrence làm rõ vì sao ngay cả trường hợp hoàn hảo cũng chậm đến thế. Mỗi thế hệ bạn chỉ loại bỏ các bản sao ở những người bị ảnh hưởng, mà những bản sao đó là cái vệt mỏng của @sec:most-copies-are-hidden. Kho bản sao lớn ở những cá thể mang truyền tiếp không bị đụng tới, và những người bị ảnh hưởng mới xuất hiện ở thế hệ kế từ hai cá thể mang gặp nhau, như trước. Bạn đang tát một trận lụt bằng một cái cốc.

::: figure fig:g1-16-selection-slow {fig=g1-16-selection-slow width=0.95 alt="Một đồ thị với số thế hệ từ 0 đến 100 trên trục ngang và tần số allele lặn từ 0 đến 0,1 trên trục dọc. Hai đường cong rơi từ trái sang phải, cả hai đều thoai thoải. Đường trên bắt đầu ở 0,1 và giảm xuống còn khoảng 0,009 vào thế hệ 100, dốc lúc đầu rồi phẳng dần. Đường dưới bắt đầu ở 0,01 và giảm gần như một dốc thoai thoải thẳng, chỉ tới khoảng 0,005, một nửa điểm xuất phát, vào thế hệ 100. Một nhãn trên đường dưới ghi bắt đầu ở 1 trên 100, chỉ còn một nửa sau 100 thế hệ. Một chú thích ghi trường hợp tốt nhất: mọi người bị ảnh hưởng đều bị ngăn sinh con."}
Chọn lọc chống lại một allele lặn hạ tần số của nó chậm đến thế nào, từ @eq:g1-16-recurrence, trong trường hợp tốt nhất có thể nơi mọi người bị ảnh hưởng đều bị ngăn sinh con. Đường dưới, cho một allele khởi đầu hiếm ở một trên một trăm, chỉ giảm còn một nửa giá trị sau một trăm thế hệ. Allele càng hiếm, sự giảm càng chậm, vì những người bị ảnh hưởng giữ một phần ngày một nhỏ hơn của các bản sao. Đây là một minh hoạ bằng tính toán cho kết quả được suy ra trong Tập E2.
:::

Ghép hai phần lại và phán quyết đã chắc chắn.

::: principle prin:g1-16-cannot-purge (Tác động lên những người bị ảnh hưởng không thể loại nhanh một allele lặn) {scope="a recessive allele at one gene in a large, randomly mating population"}
Ngăn mọi người lộ ra một tính trạng lặn không sinh con chỉ loại bỏ các bản sao của allele nằm ở các đồng hợp tử bị ảnh hưởng. Với một allele hiếm, những bản sao này là một phần nhỏ của tất cả bản sao, vì phần lớn bản sao bị giấu ở những cá thể mang khoẻ mạnh. Nên tần số allele giảm chậm, qua nhiều thế hệ ngay cả trong trường hợp tốt nhất này, và một chương trình thực tác động lên một phần những người bị ảnh hưởng, hoặc lên một tính trạng không phải một kiểu lặn đơn lẻ, còn làm được ít hơn. Ngoại lệ là một allele phổ biến, nơi một phần lớn hơn của các bản sao là thấy được và sự giảm nhanh hơn lúc đầu, dù vẫn chậm.
:::

Ngay cả khi nhượng cho tiền đề sai rằng một tính trạng là một kiểu lặn đơn giản, một chương trình triệt sản cũng không thể làm sạch allele khỏi một quần thể trong bất kì khoảng thời gian nào có ý nghĩa. Allele ẩn trong những cá thể mang mà chương trình không thấy được, và chọn lọc chống lại các đồng hợp tử thấy được thì yếu và chậm. Các nhà ưu sinh của những phần sau đã được các nhà di truyền học cùng thời họ nói điều này, và một số người trong họ hiểu nó rồi vẫn tiếp tục. Di truyền học không chống đỡ cho chương trình. Với điều đó đã được giải quyết, ta chuyển sang việc chương trình đã làm.

::: check chk:g1-16-recurrence
Hãy viết công thức truy hồi cho tần số của một allele lặn khi mọi người bị ảnh hưởng đều bị ngăn sinh sản. Vì sao số chia chỉ nhỉnh hơn một chút khi allele hiếm?
:::

::: check chk:g1-16-why-slow
Trong trường hợp tốt nhất, chọn lọc chống lại một kiểu lặn vẫn chậm. Dùng ý tưởng về các bản sao bị giấu từ @sec:most-copies-are-hidden, hãy nói bằng lời của bạn vì sao.
:::

::: check chk:g1-16-worse-in-practice
Hãy đưa ra hai lí do vì sao một chương trình triệt sản thực sẽ hạ tần số allele còn chậm hơn cả trường hợp tốt nhất của @fig:g1-16-selection-slow.
:::
