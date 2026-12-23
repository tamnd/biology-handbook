---
title: Một rủi ro từ một phả hệ
source: content/G1-genetics/14-pedigrees/06-a-risk-from-a-pedigree.md
source_hash: f718101e
translator: agent:g1-c1-14
reviewed_by: ""
---

Một gia đình đã có một đứa con mắc bệnh muốn biết cơ hội cho đứa kế tiếp, hoặc cơ hội mà một người anh em khỏe mạnh mang allele. Đọc khuôn mẫu là nửa đầu của công việc; nửa sau là một con số. Ở đây các quy luật xác suất từ Chương 3 làm công việc, áp dụng vào các kiểu gene mà phả hệ cho phép bạn suy ra. Một kết quả từ lập luận này đáng thuộc lòng, vì nó làm hầu như mọi người ngạc nhiên lần đầu, và vì nó là ví dụ mộc mạc nhất của phương pháp.

Hãy lấy một tính trạng lặn trên nhiễm sắc thể thường. Hai bố mẹ không mắc bệnh đã có một đứa con mắc bệnh, nên bạn biết ngay rằng cả hai bố mẹ là thể mang, $Aa$ và $Aa$: mỗi người hẳn đã cấp một $a$ cho đứa con mắc bệnh. Giờ hãy hỏi về một người anh hay chị em khỏe mạnh của đứa con ấy. Cơ hội mà người anh em khỏe mạnh này là một thể mang của allele là bao nhiêu?

::: figure fig:g1-14-risk-tree {fig=g1-14-risk-tree width=1 alt="Một ô Punnett cho hai bố mẹ thể mang, mỗi người có kiểu gene A hoa trên a thường. Hai giao tử của người bố, A và a, đứng đầu hai cột; hai giao tử của người mẹ, A và a, đứng đầu hai hàng. Bốn ô là, theo chiều kim đồng hồ từ trên bên trái: A hoa A hoa, A hoa a thường, a thường a thường, và A hoa a thường. Ô a thường a thường được tô đậm để cho thấy đứa con mắc bệnh. Ba ô kia là những đứa con khỏe mạnh: một A hoa A hoa và hai A hoa a thường. Một ghi chú bên phải ghi: một người anh em khỏe mạnh là một trong ba ô này, và hai trong ba mang một a thường, nên cơ hội mà một người anh em khỏe mạnh là một thể mang là hai phần ba."}
Vì sao một người anh em khỏe mạnh là một thể mang với cơ hội hai phần ba. Hai thể mang cho con theo tỷ lệ một $AA$ với hai $Aa$ với một $aa$. Một người anh em khỏe mạnh không mắc bệnh, nên không phải ô $aa$. Trong ba kiểu gene còn lại, đồng khả năng, hai là thể mang và một không phải. Vậy cơ hội mà một người anh em khỏe mạnh là một thể mang là hai trong ba, không phải một trong hai.
:::

Ý nghĩ đầu tiên là một nửa, và nó sai. @fig:g1-14-risk-tree cho thấy vì sao. Hai thể mang cho con theo tỷ lệ một $AA$ với hai $Aa$ với một $aa$: một phần tư đồng hợp không mắc bệnh, một nửa thể mang, một phần tư mắc bệnh. Một người anh em khỏe mạnh thì, theo định nghĩa, không mắc bệnh, nên họ không phải là phần tư $aa$. Gạch bỏ phần tư ấy. Còn lại ba kiểu gene đồng khả năng, $AA$, $Aa$ và $Aa$, và hai trong ba mang allele. Vậy cơ hội mà một người anh em khỏe mạnh là một thể mang là hai trong ba.

::: principle prin:g1-14-two-thirds (Một người anh em khỏe mạnh của một đứa con mắc bệnh của hai thể mang) {scope="an autosomal recessive trait, two carrier parents, a sibling known to be unaffected"}
Khi hai thể mang có con, các kiểu gene đến theo tỷ lệ $1\,AA : 2\,Aa : 1\,aa$. Một người anh em được biết là không mắc bệnh thì không thể là $aa$, nên chỉ còn lại những đứa con $AA$ và $Aa$, theo tỷ lệ một với hai. Hai trong ba này là thể mang, nên cơ hội mà một người anh em khỏe mạnh mang allele là $\tfrac{2}{3}$. Biết một sự thật về một người, ở đây là họ không mắc bệnh, làm thay đổi tỷ lệ cược: bạn chỉ đếm những kết cục phù hợp với điều bạn biết.
:::

Nước đi cho ra hai phần ba, thay vì một nửa, là bỏ đi những kết cục bạn đã loại trừ và đếm trong số những kết cục còn lại. Bạn biết người anh em khỏe mạnh, nên bạn ném bỏ phần tư mắc bệnh và đếm lại. Đây là lập luận có điều kiện, và nó là cốt lõi của việc đọc một rủi ro từ một phả hệ. Phả hệ cho bạn biết chắc chắn một số kiểu gene và thu hẹp các kiểu gene khác xuống vài khả năng; xác suất khi ấy làm phần còn lại.

Với quy tắc nhân từ Chương 3 bạn có thể xâu chuỗi các cơ hội như thế lại với nhau. Mỗi bước độc lập thì nhân vào.

::: example ex:g1-14-chain-the-risk (Cơ hội có một đứa cháu mắc bệnh)
Người anh em khỏe mạnh trên là một thể mang với cơ hội $\tfrac{2}{3}$. Giả sử họ có con với một bạn đời được biết là một thể mang, $Aa$. Để có một đứa con mắc bệnh, ba điều độc lập phải khớp hàng: người anh em là một thể mang, cơ hội $\tfrac{2}{3}$; người anh em truyền $a$, cơ hội $\tfrac{1}{2}$; bạn đời thể mang truyền $a$, cơ hội $\tfrac{1}{2}$. Theo quy tắc nhân, cơ hội có một đứa con mắc bệnh là
$$ \tfrac{2}{3} \times \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{6}. $$
Giả như người anh em là một thể mang chắc chắn, cơ hội sẽ là $\tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}$. Sự bất định về kiểu gene của người anh em hạ rủi ro từ một phần tư xuống một phần sáu.
:::

Cùng phương pháp đọc một rủi ro cho bất kỳ khuôn mẫu nào. Với một tính trạng trội trên nhiễm sắc thể thường, một đứa con của một người bố mẹ mắc bệnh dị hợp thì mắc bệnh với cơ hội một nửa, thẳng từ phép lai, và một người trưởng thành không mắc bệnh trong một gia đình như thế không thể truyền gì đi. Với một tính trạng lặn liên kết X, một con trai của một người mẹ thể mang thì mắc bệnh với cơ hội một nửa, trong khi các con gái của bà không mắc bệnh nhưng là thể mang với cơ hội một nửa. Trong mỗi trường hợp bạn đọc các kiểu gene chắc chắn từ phả hệ, gắn một cơ hội cho những kiểu gene bất định, và nhân dọc theo các bước độc lập.

::: estimate est:g1-14-carrier-son (Cơ hội một người mẹ thể mang có một con trai mắc bệnh)
Em trai của một phụ nữ có một bệnh lặn liên kết X, nên mẹ của họ là một thể mang, $X^{A}X^{a}$. Bản thân người phụ nữ không mắc bệnh. Từ người mẹ thể mang của mình, bà là một thể mang với cơ hội $\tfrac{1}{2}$: bà lấy hoặc $X^{A}$ hoặc $X^{a}$. Nếu bà là một thể mang và có một con trai, con trai ấy mắc bệnh với cơ hội $\tfrac{1}{2}$. Vậy trước khi con trai ra đời, cơ hội bà có một con trai mắc bệnh là
$$ \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}. $$
Nếu một xét nghiệm sau đó cho thấy bà là một thể mang chắc chắn, cơ hội tăng lên $\tfrac{1}{2}$ cho mỗi con trai. Phả hệ đặt tỷ lệ cược khởi đầu; một xét nghiệm có thể làm chúng sắc nét hơn.
:::

Một rủi ro chỉ bao giờ cũng là một cơ hội, không phải một phán quyết. Nó nói bao nhiêu phần của nhiều gia đình như thế sẽ thấy kết cục, không phải gia đình này sẽ thấy gì. Một cặp vợ chồng được bảo đứa con kế tiếp có một phần tư cơ hội mắc một bệnh lặn có thể có bốn đứa con khỏe mạnh hoặc hai đứa mắc bệnh; một phần tư là tỷ lệ về lâu dài, như Chương 3 đã trình bày. Điều mà phả hệ và các quy luật xác suất cho bạn là một con số thành thật để lập luận, đọc chỉ từ gia đình, mà không nhìn thấy một gene đơn lẻ nào.

::: check chk:g1-14-two-thirds-why
Hai thể mang có một đứa con mắc bệnh và vài đứa khỏe mạnh. Hãy giải thích vì sao một đứa con khỏe mạnh là một thể mang với cơ hội hai phần ba, không phải một nửa. Bạn đã loại trừ kết cục nào, và điều đó làm thay đổi phép đếm ra sao?
:::

::: check chk:g1-14-chain
Một người anh em khỏe mạnh của một đứa con mắc bệnh của hai thể mang là một thể mang với cơ hội hai phần ba. Họ có một đứa con với một bạn đời là một thể mang đã biết. Dùng quy tắc nhân, hãy tìm cơ hội đứa con này mắc bệnh.
:::

::: check chk:g1-14-risk-is-chance
Một cặp vợ chồng được bảo đứa con kế tiếp của họ có một phần tư cơ hội mắc một bệnh lặn. Hai đứa con đầu của họ đều mắc bệnh. Điều đó có làm thay đổi cơ hội cho đứa con thứ ba không? Hãy giải thích theo các sự kiện độc lập.
:::
