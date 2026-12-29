---
title: Một gene cần vật chở
source: content/F7-laboratory-methods/10-joining/01-a-gene-that-needs-a-carrier.md
source_hash: "589faa0c"
translator: agent:f7-ch10
reviewed_by: ""
---

Hãy cầm một gói men bánh mì khô trong tay. Mỗi hạt chứa hàng nghìn tế bào, và trong mỗi tế bào có một bản của gene *HSP104*, hoặc hai. Bạn có hàng tỉ bản, vậy mà không làm được một thí nghiệm nào với chúng. Gene ấy quá hiếm giữa quá nhiều thứ khác.

Hiếm đến đâu? Gene là một dòng chữ đánh vần ra một protein gồm 908 amino acid. Ba chữ ứng với một amino acid, và ba chữ nữa nói "dừng". Vậy dòng chữ có $3 \times 908 + 3 = 2727$ cặp chữ. Một bộ DNA đầy đủ của nấm men có khoảng 12 068 000 [@goffeau1996]. Tức là khoảng 4 400 chữ mới có một chữ của gene.

::: example ex:f7-10-a-microgram-of-one-gene (Bao nhiêu tế bào mới chứa một micrôgam của một gene?)
*Câu hỏi.* Bạn muốn có \qty{1}{\micro g} gene *HSP104*, tức một phần triệu gam. Bạn phải gom bao nhiêu tế bào nấm men, mỗi tế bào có một bản?

*Bước 1. Khối lượng một bản.* Một cặp chữ nặng khoảng \qty{650}{g/mol}. Vậy một mol của gene nặng $2727 \times 650 = 1\,772\,550$ gam. Một mol có $\const{N_A}$ bản, nên một bản nặng $\qty{1772550}{g/mol}/\const{N_A} = \qty{2.94e-18}{g}$.

*Bước 2. Số bản.* $10^{-6}/(2.94 \times 10^{-18}) = 3.4 \times 10^{11}$, tức 340 tỉ.

*Bước 3. Phần DNA còn lại.* Gene là một phần trong $12\,068\,000/2727 = 4425$ phần. Cứ mỗi micrôgam của gene lại kèm hơn bốn nghìn micrôgam DNA khác.

*Trả lời.* Mọi bản từ khoảng 340 tỉ tế bào.
:::

## Hai cách làm ra nhiều từ ít

Một cách bạn đã biết từ Chương 9, Nhân bản DNA. [[polymerase-chain-reaction|Phản ứng chuỗi polymerase]] sao chép đoạn nằm giữa hai mồi ngắn hết lần này đến lần khác. Nó nhanh, và nó cho nhiều DNA. Nhưng một ống bản sao là ngõ cụt theo ba nghĩa. Ống sẽ cạn. Trong ống có nhiều phân tử hơi khác nhau, vì mỗi lần sao chép mắc vài lỗi. Và DNA trong ống không làm ra protein.

Cách kia là để tế bào sống sao chép. Một vi khuẩn như *Escherichia coli* sao chép toàn bộ DNA của nó trước khi phân chia, với ít lỗi, và nó chỉ cần chút nước dùng và hơi ấm. Sau ba mươi lượt, một tế bào đã thành khoảng một tỉ. Nếu gene nằm trong tế bào và được sao chép cùng phần còn lại, ít nhất có một tỉ bản của nó. Tất cả đều là con cháu của một phân tử. Đó là nghĩa của từ *dòng*: một nhóm có chung một tổ tiên.

::: definition def:f7-10-molecular-cloning (Tách dòng phân tử) {lean="none: a way of working, not a statement with a proof"}
**Tách dòng phân tử** là nối một mảnh DNA vào một vật chở mà tế bào sao chép, rồi nuôi nhiều tế bào từ một tế bào đã nhận phân tử đã nối.
:::

Sao không ném luôn gene vào vi khuẩn? Trong vi khuẩn, các enzyme thường ăn một mảnh DNA rời từ hai đầu của nó. Dù mảnh ấy còn nguyên, tế bào cũng không sao chép nó. Việc sao chép chỉ bắt đầu ở những đoạn chữ nhất định, và phần lớn gene không có đoạn nào như thế. Sau mỗi lần phân chia, mảnh ấy vẫn ở lại trong một tế bào, giữa ngày càng nhiều tế bào khác.

## Ba phần của một vật chở

Nhiều vi khuẩn mang những vòng DNA nhỏ bên cạnh vòng chính. Một vòng nhỏ như thế gọi là *plasmid*. Nó có điểm khởi đầu sao chép riêng, nên tế bào sao chép nó và truyền nó đi. Nếu một gene được nối vào vòng, gene ấy đi cùng với vòng. @fig:f7-10-carrier cho thấy ba phần mà một vòng cần cho việc này, và chuyện gì hỏng nếu thiếu từng phần.

::: figure fig:f7-10-carrier {fig=f7-10-carrier width=1 alt="Bên trái, một vòng lớn màu xám hở ở phía trên. Một mảnh xanh dương có đầu mũi tên treo trên chỗ hở: chỗ cho đoạn chèn. Một hình tròn rỗng ở phía dưới bên phải là điểm khởi đầu sao chép. Một mũi tên cam có sọc ở phía dưới bên trái là dấu để chọn. Bên phải, ba tấm thẻ. Không có điểm đầu: một tế bào có một vòng phân chia, và một trong hai tế bào mới không có vòng. Không có dấu: năm tế bào trông giống nhau, và một tế bào chứa một vòng. Không có chỗ riêng: một vòng có mũi tên cam sọc bị một mảnh xanh dương cắt làm đôi."}
Ba phần của một vật chở, và điều bị mất khi thiếu từng phần. Không có điểm khởi đầu thì vòng không được sao chép. Không có dấu thì không ai tìm ra số ít tế bào giữ nó. Không có chỗ riêng thì đoạn chèn rơi vào một phần đang cần. Đây là hình vẽ: vòng thật là một sợi cuộn trong nước, và các phần không theo tỉ lệ.
:::

*Điểm khởi đầu sao chép.* Đoạn chữ này là nơi bộ máy sao chép của tế bào bắt đầu. Nó cũng định ra một tế bào giữ bao nhiêu vòng: vài vòng với điểm khởi đầu này, vài trăm vòng với điểm khác.

*Dấu để chọn.* Ít tế bào nhận được một vòng, như bạn sẽ thấy ở @sec:blue-white-and-green-colonies. Dấu thường dùng là một gene cho phép tế bào lớn lên trên thức ăn có một loại [[antibiotic>|kháng sinh]] nhất định. Tế bào không có vòng thì không lớn được ở đó. Vậy cái dấu không tìm ra tế bào hiếm. Nó lấy đi mọi tế bào còn lại.

*Chỗ cho đoạn chèn.* Phải mở vòng ở đâu đó để đưa mảnh mới vào. Nếu nó mở ngay ở điểm khởi đầu hay ở cái dấu, sau đó cái vòng thành vô dụng. Vì vậy vật chở có một đoạn ngắn mà không thứ gì phụ thuộc vào, và enzyme mở được vòng ở đó chứ không ở nơi nào khác.

::: definition def:f7-10-cloning-vector (Vector tách dòng) {lean="none: named by its parts and its use"}
**Vector tách dòng** là một phân tử DNA đưa một mảnh đã nối vào tế bào và được sao chép ở đó. Nó có một điểm khởi đầu sao chép, một dấu để chọn, và một chỗ cho đoạn chèn.
:::

Năm 1973 Stanley Cohen, Annie Chang, Herbert Boyer và Robert Helling nối hai vòng như thế trong một cái ống, và vi khuẩn lớn lên với vòng đã nối, mang dấu của cả hai [@cohen1973]. Tập G2 kể họ làm thế nào, và sau đó người ta tranh luận ra sao về điều nên được phép.

Trở lại với *HSP104*. Giả sử một vi khuẩn có 100 vòng mang gene phân chia ba mươi lần. Ta có $2^{30} \times 100 = 1.07 \times 10^{11}$ bản, tức khoảng \qty{0.3}{\micro g} gene. Lượng ấy đến từ một tế bào và một ống nhỏ nước dùng, và trong đó không có DNA nấm men nào khác. Số vòng ở đây là một giả định.

::: check chk:f7-10-three-parts
Ba vật chở, mỗi cái hỏng một phần. Bạn thấy gì trên đĩa có kháng sinh trong từng trường hợp?

1. Thiếu điểm khởi đầu sao chép.
2. Thiếu gene chống kháng sinh.
3. Mảnh được nối vào giữa gene chống kháng sinh.
:::

::: check chk:f7-10-tube-or-colony
Bạn muốn đo xem một protein nấm men gỡ những cục vón do nóng nhanh đến đâu, và bạn cần một phần nghìn gam protein ấy. Vì sao một ống bản sao từ phản ứng chuỗi polymerase là chưa đủ, và một vật chở trong tế bào thêm được điều gì?
:::
