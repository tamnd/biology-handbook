---
title: Đọc một bảng bổ trợ
source: content/G1-genetics/07-one-gene-or-two/03-reading-a-complementation-table.md
source_hash: 931369fa
translator: agent:g1-c1-07
reviewed_by: ""
---

Một phép thử so sánh hai đột biến. Trong công việc thực tế bạn có nhiều thể đột biến cùng lúc, tất cả có cùng kiểu hình, và bạn muốn biết chúng rơi vào bao nhiêu gene. Bạn thử từng cặp lần lượt, mỗi cặp ở cách sắp xếp trans, và ghi lại liệu cặp đó có bổ trợ không. Bản ghi là một bảng bổ trợ: một lưới với các thể đột biến xuống bên cạnh và ngang trên đầu, và trong mỗi ô một dấu cho kết quả của cặp đó. Một dấu cộng nghĩa là cặp bổ trợ nhau, nên hai cái ở các gene khác nhau; một dấu trừ nghĩa là cặp không bổ trợ nhau, nên hai cái ở cùng một gene. @fig:g1-07-complementation-table cho thấy một ví dụ đã giải.

::: figure fig:g1-07-complementation-table {fig=g1-07-complementation-table width=0.72 alt="Một lưới sáu nhân sáu, với các thể đột biến m1 đến m6 dán nhãn các hàng và cùng các thể đột biến dán nhãn các cột. Mỗi ô chứa một dấu cộng hoặc một dấu trừ. Đường chéo toàn dấu trừ. Các ô cho những cặp trong m1, m3 và m5 là dấu trừ; các ô cho những cặp trong m2, m4 và m6 là dấu trừ; mọi ô giữa tập thứ nhất và tập thứ hai là dấu cộng. Một chú giải ghi dấu trừ là không bổ trợ, cùng gene; dấu cộng là bổ trợ, gene khác nhau. Các hàng và cột đã được nhóm lại sao cho hai khối dấu trừ nằm cạnh nhau, và hai dấu ngoặc bên phải đánh dấu nhóm A, gồm m1, m3 và m5, và nhóm B, gồm m2, m4 và m6."}
Một bảng bổ trợ cho sáu thể đột biến (một minh họa đã giải, không phải dữ liệu thật). Mỗi cặp được thử ở trans và chấm điểm dấu cộng cho bổ trợ hoặc dấu trừ cho không bổ trợ. Các dấu trừ rơi vào hai khối: m1, m3 và m5 đều không bổ trợ nhau, và m2, m4 và m6 đều không bổ trợ trong nội bộ, trong khi mọi cặp bắc qua hai khối đều bổ trợ. Sáu thể đột biến sắp vào hai nhóm bổ trợ, nên kiểu hình là công việc của hai gene.
:::

Hãy đọc bảng bằng cách tìm các khối dấu trừ. Một thể đột biến luôn không bổ trợ chính nó, nên đường chéo toàn dấu trừ; hãy bỏ qua nó. Trong phần còn lại, hai đột biến chia nhau một dấu trừ khi chúng không che được cho nhau, điều này đánh dấu chúng là cùng một gene. Gom mọi đột biến không bổ trợ một đột biến cho trước, và bạn có một tập trong đó mọi cặp đều không bổ trợ: một nhóm là một gene. Trong hình, m1, m3 và m5 tạo nên một tập như vậy, mọi cặp dấu trừ, và m2, m4 và m6 tạo nên một tập khác. Bắc qua hai tập mọi cặp đều dấu cộng. Sáu thể đột biến rơi vào hai nhóm, nên hai gene cho ra một kiểu hình này.

Mỗi nhóm như vậy có một tên gọi.

::: definition def:complementation-group (Nhóm bổ trợ)
Một **nhóm bổ trợ** là một tập các đột biến đều không bổ trợ nhau, trong khi mỗi cái bổ trợ những đột biến ngoài tập. Mọi đột biến trong nhóm đã phá vỡ cùng một gene, nên một nhóm bổ trợ là định nghĩa di truyền của một gene: một nhóm, một gene. Để đếm các gene đằng sau một kiểu hình chung, hãy sắp các thể đột biến vào các nhóm bổ trợ và đếm các nhóm.
:::

Bảng làm nhiều hơn là đếm gene. Nó cũng gán mỗi thể đột biến mới vào gene của nó. Khi bạn tìm thấy một thể đột biến hoa trắng mới, bạn không cần đoán nó đã phá vỡ gene nào; bạn lai nó với một thể đột biến đã biết từ mỗi nhóm và đọc hàng. Nó không bổ trợ các thành viên của gene chính nó và bổ trợ tất cả những cái khác, nên một hàng dấu cộng và dấu trừ đặt nó vào chỗ ngay lập tức. Trong tay Benzer, như các mục sau cho thấy, điều này thành một cách nhanh để sắp hàng ngàn thể đột biến vào các gene của chúng trước khi bất kỳ việc lập bản đồ tinh hơn nào bắt đầu.

Hai điều cần cẩn thận giữ cho bảng trung thực. Thứ nhất, phép thử cần các đột biến lặn. Một đột biến trội biểu hiện ngay cả khi có một bản sao tốt, nên nó sẽ đọc thành không bổ trợ vì lý do sai, và bạn phải để riêng những đột biến như vậy. Thứ hai, thỉnh thoảng hai đột biến ở cùng một gene có vẻ bổ trợ nhau một chút, vì hai bản sao bị vỡ khác nhau của một sản phẩm đôi khi có thể giúp nhau hoạt động. Điều này gọi là bổ trợ nội gene, và nó yếu và một phần. Bạn gặp nó như một nếp gấp, không phải một quy tắc: sự bổ trợ mạnh, sạch đánh dấu các gene khác nhau, và một sự không bổ trợ rõ ràng đánh dấu một gene.

::: check chk:g1-07-read-table
Trong một bảng bổ trợ, một dấu cộng nghĩa là gì và một dấu trừ nghĩa là gì? Vì sao đường chéo luôn là dấu trừ, và vì sao bạn bỏ qua nó khi đếm các gene?
:::

::: check chk:g1-07-count-groups
Bốn thể đột biến cho bảng kết quả trans này: a và b không bổ trợ nhau; c và d không bổ trợ nhau; mọi cặp khác đều bổ trợ. Có bao nhiêu gene đang hoạt động, và thể đột biến nào thuộc mỗi gene?
:::

::: check chk:g1-07-group-is-gene
Vì sao một nhóm bổ trợ tương ứng với một gene? Nếu bạn tìm thấy một thể đột biến mới có cùng kiểu hình, bạn dùng các thể đột biến đã biết thế nào để đặt nó vào gene của nó với một hàng thử duy nhất?
:::
