---
title: Ít chỉ thị thế nào thì gọi được tên một người
source: content/F11-bioethics-and-biosafety/05-genes-and-privacy/02-how-few-markers-name-a-person.md
source_hash: "d644ca8d"
translator: agent:f11-ch05
reviewed_by: ""
---

Trong cơ sở dữ liệu DNA của bang Arizona, hai người có cùng một hồ sơ ở chín vị trí của hệ gene. Cơ sở dữ liệu ấy có 65 493 hồ sơ, và ước tính cho hồ sơ này là 1 trên 754 triệu [@weir2007]. Có ai đã nhầm chăng? Năm 2007, nhà thống kê Bruce Weir trả lời rằng phát hiện ấy không có gì bất ngờ.

## Một chỉ thị, chín ô

Một *chỉ thị* là một vị trí trong hệ gene nơi con người khác nhau, và người ta biết ở đó có những dạng nào. Hãy lấy trường hợp đơn giản nhất: hai dạng, $A$ và $B$, phổ biến như nhau. Bạn nhận một dạng từ mẹ và một dạng từ cha. Vì thế [[genotype>|kiểu gene]] của bạn là $AA$, $AB$ hoặc $BB$, với các xác suất 1/4, 1/2 và 1/4, như hai lần tung một đồng xu.

Khả năng một người lạ trùng với bạn lớn bao nhiêu? Hãy viết kiểu gene của bạn dọc theo cạnh bên của một bảng và kiểu gene của người lạ dọc theo cạnh trên. Hai người không có họ với nhau, nên xác suất của mỗi ô là tích của hàng và cột.

| | $AA$, 1/4 | $AB$, 1/2 | $BB$, 1/4 |
| --- | --- | --- | --- |
| $AA$, 1/4 | **1/16** | 1/8 | 1/16 |
| $AB$, 1/2 | 1/8 | **4/16** | 1/8 |
| $BB$, 1/4 | 1/16 | 1/8 | **1/16** |

Hai người trùng nhau trên đường chéo, ở các ô có số in đậm, và chúng cộng lại thành 6/16, tức 3/8.

Vậy một chỉ thị gần như chẳng nói gì. Một chỉ thị thứ hai trên một nhiễm sắc thể khác là một lần tung đồng xu mới ([[independent-assortment>|phân li độc lập]]). Trong 3/8 số người trùng ở chỉ thị thứ nhất, lại có 3/8 trùng ở chỉ thị thứ hai, và còn lại 9/64.

::: definition def:random-match-probability (Xác suất trùng ngẫu nhiên) {lean="none: a term in words; the counting is in the proposition below"}
**Xác suất trùng ngẫu nhiên** của một bộ chỉ thị là khả năng để hai người được lấy ngẫu nhiên từ một quần thể, không phải họ hàng của nhau, có cùng kiểu gene ở từng chỉ thị.
:::

::: proposition prop:f11-05-match-over-markers (Trùng nhau ở nhiều chỉ thị)
Một quần thể ngẫu phối, và ta lấy ra hai người không phải họ hàng của nhau. Họ trùng nhau ở chỉ thị 1 với xác suất $m_1$, ở chỉ thị 2 với xác suất $m_2$, và cứ thế đến chỉ thị $k$, và các chỉ thị độc lập với nhau. Khi đó xác suất để hai người trùng nhau ở cả $k$ chỉ thị là
$$ P_k = m_1 m_2 \cdots m_k. $$ {#eq:f11-05-product}
Khi mỗi chỉ thị có hai dạng phổ biến như nhau, ta có $P_k = (3/8)^k$.
:::

::: proof
Các chỉ thị độc lập, nên hai người trùng nhau ở chỉ thị 1 và 2 với xác suất $m_1 m_2$. Giả sử họ trùng nhau ở tất cả $k-1$ chỉ thị đầu với xác suất $m_1 \cdots m_{k-1}$. Chỉ thị $k$ độc lập với các chỉ thị kia, nên xác suất này được nhân với $m_k$. Từng bước một, ta được tích cho mỗi $k$.

Bây giờ cho một chỉ thị có hai dạng, mỗi dạng chiếm tỉ lệ 1/2. Với ngẫu phối, các kiểu gene có tỉ lệ 1/4, 1/2 và 1/4 ([[hardy-weinberg-principle>|định luật Hardy-Weinberg]]), và kiểu gene của một người lạ không nói gì về người kia. Vậy cả hai cùng là $AA$ với xác suất 1/16, cùng là $AB$ với xác suất 1/4 và cùng là $BB$ với xác suất 1/16. Không có hai trường hợp nào xảy ra cùng lúc, nên các xác suất cộng lại thành 3/8. Mỗi thừa số trong $k$ thừa số là 3/8, và tích là $(3/8)^k$.
:::

::: example ex:f11-05-thirty-markers (Ba mươi chỉ thị và tất cả những người khác)
Với 30 chỉ thị loại này, hai người lạ trùng nhau với xác suất
$$ (3/8)^{30} = 1.66 \times 10^{-13}, $$
khoảng 1 trên 6 triệu triệu. Trong 8 tỉ người khác, khoảng bằng số người đang sống, số người lạ trùng với một người cho trước trung bình là
$$ 8 \times 10^{9} \times 1.66 \times 10^{-13} = 0.0013. $$
Vậy ba mươi vị trí, chọn cho khéo, gọi được tên một người giữa tất cả mọi người (@fig:f11-05-how-many-markers). Hệ gene có ba tỉ vị trí.
:::

::: figure fig:f11-05-how-many-markers {fig=f11-05-how-many-markers width=1 alt="Một đồ thị: trục ngang là số chỉ thị từ 0 đến 30, trục đứng là xác suất trùng nhau ở tất cả các chỉ thị, từ 1 xuống đến 10 mũ trừ 14. Một đường dốc, hai người lạ, kết thúc ở 1,7 nhân 10 mũ trừ 13. Một đường thoải hơn, anh chị em ruột, kết thúc ở 1,6 nhân 10 mũ trừ 7. Đường dốc cắt một đường ngang đứt nét, 1 trên 8 tỉ, giữa 23 và 24 chỉ thị."}
Xác suất trùng nhau ở tất cả các chỉ thị. Mỗi vạch xuống là một thừa số 100. Người lạ đi qua mức "một người giữa tất cả mọi người" ở giữa 23 và 24 chỉ thị, còn anh chị em ruột vẫn ở cao hơn mức ấy nhiều ngay cả với 30 chỉ thị.
:::

::: simulation sim:f11-05-whois (Bao nhiêu dấu chuẩn thì chỉ ra một người?) {sim=whois}
Chương trình `whois` tạo ra những người tự đặt ra có các dấu chuẩn di truyền. Mỗi dấu chuẩn có hai dạng phổ biến như nhau, và các dấu chuẩn độc lập với nhau. Hai người không có họ hàng trùng nhau ở một dấu chuẩn với xác suất $3/8$, và ở $k$ dấu chuẩn với xác suất $(3/8)^k$. Một đám đông 1 000 000 người tạo thành gần 500 000 triệu cặp. Với 10 dấu chuẩn, số cặp trùng nhau dự kiến là 27 496 806, với 20 dấu chuẩn là 1 512, và với 30 dấu chuẩn là 0,0832. Ở 30 dấu chuẩn, xác suất của một cặp là khoảng $1.7 \times 10^{-13}$. Họ hàng làm câu trả lời thay đổi. Hai anh chị em ruột trùng nhau ở một dấu chuẩn với xác suất $19/32$, và ở 30 dấu chuẩn với khoảng $1.6 \times 10^{-7}$. Như vậy là thường gấp khoảng một triệu lần so với hai người không có họ hàng. Chương trình cũng rút ngẫu nhiên 200 000 cặp cho mỗi số dấu chuẩn từ 1 đến 8. Ở 8 dấu chuẩn, 74 cặp không có họ hàng trùng nhau, trong khi dự kiến là 78, và 3 056 cặp anh chị em, trong khi dự kiến là 3 089.

*Điều nó bỏ qua.* Các dạng thật không phổ biến như nhau, và những dấu chuẩn nằm gần nhau trên một nhiễm sắc thể được truyền đi cùng nhau. Một đám đông thật có nhiều người họ hàng, và một lần đọc thật có sai sót. Chương trình chỉ so sánh những cặp do chính nó tạo ra. Nó không thể quyết định ai đó có được phép thu thập, giữ hay chia sẻ các dấu chuẩn của một người hay không.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F11/whois -q 1/10`. Bây giờ một dạng của mỗi dấu chuẩn là hiếm. Trước khi xem kết quả, hãy nói hai người trùng nhau thường hơn hay ít hơn. Họ trùng nhau ở một dấu chuẩn trong 0,689 số trường hợp, vì phần lớn mọi người có hai bản sao của dạng phổ biến. Ở 30 dấu chuẩn, số cặp trùng nhau dự kiến trong đám đông bây giờ là 6 886 208.
:::

## Một người so với danh sách, hay mọi người so với mọi người

Trở lại Arizona. Con số 1 trên 754 triệu là xác suất cho *một* cặp. Nhưng cả cơ sở dữ liệu đã được so với chính nó, và 65 493 người tạo thành khoảng 2 145 triệu cặp. Trong số đó bạn kì vọng có từ hai đến ba cặp trùng nhau. Weir tính ra rằng ít nhất một cặp xuất hiện với xác suất khoảng 94 phần trăm [@weir2007]. Vậy một cặp trong một cơ sở dữ liệu lớn không cho thấy ước tính là sai.

"Không ai khác có hồ sơ của bạn" và "không có hai người nào có cùng hồ sơ" là hai câu khác nhau. Với ba mươi chỉ thị, câu thứ nhất đúng tính trung bình, mà vẫn có hơn năm triệu cặp trong tất cả các cặp người đang sống trùng nhau.

## Anh chị em, và điều mà công thức che đi

Công thức đúng cho người lạ. Anh chị em ruột rút các dạng của mình từ cùng bốn dạng của cha mẹ, và họ trùng nhau ở một chỉ thị với xác suất 19/32, hơn một nửa (@exr:f11-05-siblings-by-hand). Với tám chỉ thị, xác suất là khoảng 1 trên 65 cho anh chị em ruột, và 1 trên 2 557 cho người lạ.

Vì thế một toà án nên nghe về bốn điều trước khi nghe một con số bé tí.

- *Họ hàng.* Có thể nào người ở đó là một người anh em trai?
- *Các nhóm người.* Một dạng hiếm trong cả nước có thể phổ biến trong một thung lũng.
- *Chỉ thị liên kết.* Những vị trí nằm gần nhau trên một nhiễm sắc thể được di truyền cùng nhau ([[linkage>|liên kết gene]]), nên tích không được tính chúng hai lần.
- *Lỗi.* Hai ống mẫu có thể bị đổi chỗ. Nếu việc này xảy ra một lần trong 10 000 xét nghiệm, một con số hư cấu, thì một lần trùng sai có xác suất khoảng 1 trên 10 000, cho dù công thức nói gì.

Con số nhỏ trả lời câu hỏi "khả năng một người lạ trùng do ngẫu nhiên là bao nhiêu?". Nó không trả lời "khả năng có nhầm lẫn là bao nhiêu?", và càng không trả lời "khả năng chính người này đã làm việc đó là bao nhiêu?"

::: lab lab:f11-05-cards-of-markers (Mười tấm thẻ và một đồng xu) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=10 people=none control="the count that the formula gives for each number of markers"}
*Câu hỏi.* Sau bao nhiêu chỉ thị thì trong mười tấm thẻ không còn hai tấm nào trùng nhau?

*Dự đoán của bạn.* Hãy viết ra trước.

::: safety
Mọi người trong bài thực hành này đều là hư cấu. Đừng dùng một kết quả xét nghiệm thật, của bạn hay của bất kì ai khác.
:::

*Bạn cần.* Mười tấm thẻ giấy, một cây bút, hai đồng xu.

*Các bước.*

1. Đánh số các thẻ từ 1 đến 10. Viết các số từ 1 đến 8 dọc theo cạnh mỗi thẻ, cho tám chỉ thị.
2. Với mỗi chỉ thị của mỗi thẻ, tung cả hai đồng xu. Hai mặt ngửa là $AA$, một ngửa một sấp là $AB$, hai mặt sấp là $BB$.
3. Xếp các thẻ thành một hàng và che mọi dòng trừ dòng thứ nhất. Đếm các cặp thẻ trùng nhau. Mười thẻ tạo thành 45 cặp.
4. Mở dòng thứ hai, và đếm các cặp trùng ở cả hai dòng. Cứ thế làm đến dòng thứ tám.

| Số chỉ thị đã mở | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số cặp trùng, kì vọng | 45 | 16,9 | 6,3 | 2,4 | 0,9 | 0,3 | 0,1 |
| Số cặp trùng, thẻ của bạn | 45 | | | | | | |

*Phân tích.* Sau chỉ thị nào thì thẻ 1 đứng một mình, và sau chỉ thị nào thì cả mười thẻ đều thế? Vì sao con số thứ hai không nhỏ hơn?

*Bài này cho thấy gì và không cho thấy gì.* Mười tấm thẻ là ít, nên các số đếm của bạn sẽ khác hàng ở trên. Trong bài không có họ hàng, không có chỉ thị liên kết và không có lỗi của phòng xét nghiệm.

:::

::: check chk:f11-05-pairs-not-people
Vì sao một danh sách 65 493 người chứa hàng nghìn triệu cơ hội để trùng nhau, chứ không phải 65 493?
:::
