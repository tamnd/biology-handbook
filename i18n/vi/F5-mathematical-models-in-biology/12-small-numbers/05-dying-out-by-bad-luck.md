---
title: Tuyệt chủng vì không may
source: content/F5-mathematical-models-in-biology/12-small-numbers/05-dying-out-by-bad-luck.md
source_hash: "ad41b801"
translator: agent:f5-ch12
reviewed_by: ""
---

Năm 1980, cả loài chim robin đen, *Petroica traversi*, chỉ còn năm con. Chúng sống ở quần đảo Chatham, phía đông New Zealand, và chỉ một cặp trong số đó sinh sản [@massaro2013; @hautphenne2024]. Người ta chuyển trứng sang tổ của một loài chim khác, và năm 1998 có khoảng 200 con robin. Tất cả đều là con cháu của một cặp ấy. Nếu không ai giúp thì sao? Một quần thể đang tăng vẫn có thể tuyệt chủng vì không may, khi nó nhỏ.

## Sinh và chết của mỗi con chim

Chỉ tính các con cái, vì mỗi con cái mới cần có một con mẹ. Trong một khoảng ngắn $dt$, mỗi con cái có một con gái với xác suất $b\,dt$ và chết với xác suất $d\,dt$. Với $n$ con cái, bước lên có tốc độ $b\,n$ và bước xuống có tốc độ $d\,n$. Tại $n = 0$, cả hai bằng không. Số không là một cái bẫy.

Từ năm 1989, đàn robin trên đảo Rangatira được để tự sống. Sophie Hautphenne và Brendan Patch khớp mô hình với số con cái đếm được ở đó [@hautphenne2024]. Họ tìm được 0,28 lần sinh và 0,24 lần chết cho mỗi con cái trong một năm. Sai số lớn, khoảng 0,10 cho mỗi con số. Trung bình tăng theo $b - d$, khoảng 5 phần trăm mỗi năm.

@fig:f5-12-twenty-flocks cho thấy mô hình làm gì với các tốc độ này. Mỗi đường mảnh là một đàn, và đường đậm là trung bình.

::: figure fig:f5-12-twenty-flocks {fig=f5-12-twenty-flocks width=1 alt="Hai đồ thị của số con cái trong 26 năm. Ô a, bắt đầu với 3 con cái: trong hai mươi đường bậc thang mảnh, mười một đường kết thúc ở 0, mỗi đường tại một dấu chéo, và ba đường kết thúc trên 20. Một đường cong đậm, là trung bình, tăng từ 3 lên 11. Ô b, bắt đầu với 30 con cái: hai mươi đường mảnh xoè ra như cái quạt, và không đường nào chạm 0. Trung bình tăng từ 30 lên 109. Các chấm của số con cái đếm được, từ 30 năm 1989 đến 118 năm 2015, nằm giữa các đường."}
Hai mươi đàn mô phỏng với tốc độ sinh và chết của chim robin đen. (a) Từ 3 con cái, mười một trong hai mươi đàn tuyệt chủng trong vòng 26 năm. (b) Từ 30 con cái, không đàn nào tuyệt chủng. Các chấm là số con cái đếm được trên đảo Rangatira từ 1989 đến 2015 [@hautphenne2024].
:::

Ở ô a, trung bình tăng, vậy mà mười một đàn kết thúc ở số không. Vài đàn gặp may từ sớm giữ cho trung bình ở trên cao. Không con chim nào trong các đàn đã mất yếu hơn, vì tất cả có cùng $b$ và cùng $d$.

## Xác suất tuyệt chủng

Gọi $q$ là xác suất để dòng dõi của một con cái một ngày nào đó tuyệt chủng. Hãy chờ bước đầu tiên trong đời nó. Như trong phương pháp của Gillespie, cái chết đến trước với phần $d/(b+d)$, và một con gái đến trước với phần $b/(b+d)$. Nếu nó chết trước, dòng dõi của nó chấm dứt. Nếu một con gái đến trước, có hai con cái, và *cả hai* dòng dõi đều phải tuyệt chủng. Hai dòng không phụ thuộc nhau, nên xác suất cho việc ấy là $q \times q$:

$$ q = \frac{d}{b+d} + \frac{b}{b+d}\,q^2 . $$ {#eq:f5-12-line}

::: derivation der:f5-12-line (Giải tìm xác suất để một dòng dõi chấm dứt) {lean="none: school algebra with a choice between two roots, written out here"}
Nhân @eq:f5-12-line với $b + d$ và chuyển mọi số hạng về một vế. Ta được $b\,q^2 - (b + d)\,q + d = 0$, và vế trái tách thành $(q - 1)(b\,q - d) = 0$. Vậy $q = 1$ hoặc $q = d/b$. Xác suất không thể lớn hơn 1. Nếu $d$ lớn hơn $b$, chỉ còn lại $q = 1$: dòng dõi chắc chắn tuyệt chủng. Nếu $b$ lớn hơn $d$, giá trị nhỏ hơn $q = d/b$ là giá trị đúng, vì xác suất đã chấm dứt bắt đầu từ 0 và tăng cho đến khi gặp giá trị đầu tiên mà nó có thể dừng.
:::

Nếu $n_0$ con cái mở đầu đàn, cả $n_0$ dòng dõi đều phải chấm dứt.

::: law law:f5-12-extinction (Xác suất tuyệt chủng vì không may) {evidence=lab:f5-12-coins-of-birth-and-death lean="none: derived in the text from the first step of one line"}
Mỗi cá thể có tốc độ sinh $b$ và tốc độ chết $d$, các tốc độ không bao giờ thay đổi, và các cá thể không ảnh hưởng đến nhau. Nếu $b > d$, một quần thể bắt đầu với $n_0$ cá thể tuyệt chủng với xác suất
$$ q^{n_0} = \left(\frac{d}{b}\right)^{n_0} . $$ {#eq:f5-12-extinction}
Nếu $b \le d$, nó chắc chắn tuyệt chủng.
:::

Hãy thử trường hợp $b = d$. Công thức cho 1. Trung bình mãi mãi giữ nguyên, vậy mà cuối cùng mọi quần thể đều tuyệt chủng.

::: example ex:f5-12-robins (Chim robin từ một, từ ba và từ ba mươi con cái)
Với bốn chữ số, các tốc độ khớp được là 0,2845 lần sinh và 0,2350 lần chết trong một năm [@hautphenne2024]. Xác suất cho một dòng dõi là $0.2350/0.2845 = 0.826$. Với ba con cái, nó là $0.826^3 = 0.56$, và với ba mươi con, nó là $0.826^{30} = 0.003$.
:::

Vậy câu trả lời cho dự đoán thứ hai của bạn là hơn một nửa. Với một con cái sinh sản, đàn sẽ mất trong khoảng 83 trên 100 trường hợp. Hai mươi lăm con cái đưa mối nguy xuống dưới 1 phần 100. Vì thế vài con vật đầu tiên của một cuộc giải cứu có ý nghĩa rất lớn.

Các con chim của năm 1980 sống trên một hòn đảo khác với những con đã cho ta các tốc độ, và có người giúp chúng. Công thức chỉ nói may rủi sẽ làm gì với các tốc độ của Rangatira.

## Nhìn vào các hòn đảo

Jared Diamond và Lee Jones tập hợp các loài chim sinh sản ở quần đảo Channel của California, từng đảo một [@diamond1980; @jones1976]. Ở đó, một quần thể là một loài chim trên một hòn đảo. @fig:f5-12-islands đặt công thức bên cạnh các quần thể đã biến mất kể từ những cuộc khảo sát đầu tiên.

::: figure fig:f5-12-islands {fig=f5-12-islands width=1 alt="Ô a, công thức: xác suất tuyệt chủng giảm từ 0,83 với một con cái xuống 0,56 với ba, 0,15 với mười và gần 0 với ba mươi. Ô b, chim ở quần đảo Channel: phần trăm quần thể mất đi theo số cặp sinh sản, trên thang luỹ thừa của mười. Tám chấm: 45, 30, 8, 13, 0, 5, 0 và 0, từ 1 đến 3 cặp cho đến hàng nghìn cặp."}
Quần thể nhỏ bị mất thường hơn. (a) Xác suất tuyệt chủng với các tốc độ của chim robin đen, theo @eq:f5-12-extinction. (b) Các quần thể chim ở quần đảo Channel đã biến mất kể từ những cuộc khảo sát đầu tiên. Các giá trị được đọc từ một đồ thị và có thể lệch khoảng một phần trăm [@diamond1980].
:::

Gần một nửa số quần thể có một đến ba cặp đã biến mất, còn trong các quần thể trên 1 000 cặp thì không có quần thể nào. Chiều hướng đúng như của mô hình. Độ lớn thì không phải là phép thử cho mô hình, vì ta không biết $b$ và $d$ của mỗi loài chim. Một quần thể cũng có thể nhỏ vì nơi sống của nó đang xấu đi. Khi ấy nơi sống xấu, chứ không phải may rủi, chấm dứt nó.

## Hai loại không may

Trong mô hình, mỗi con chim có may rủi riêng, và trong một đàn lớn, may và rủi bù trừ nhau. Một trận cháy hay một mùa đông khắc nghiệt đến với mọi con chim trong cùng một năm, như phần chung của độ nhiễu tác động đến cả hai màu. Loại này không bù trừ. Gà heath hen, một dạng của gà đồng cỏ lớn *Tympanuchus cupido*, cuối cùng chỉ còn sống trên một hòn đảo, Martha's Vineyard. Năm 1916 một người quan sát thấy khoảng 800 con ở đó. Tháng 5 năm ấy, một trận cháy tràn qua nơi sinh sản, và người ta nghĩ còn lại chưa đến 100 con. Con cuối cùng được nhìn thấy năm 1932 [@kamm2015]. Với 800 con chim, @eq:f5-12-extinction cho mối nguy gần bằng không. Người ta đã hỏi nó về nhầm loại may rủi.

::: check chk:f5-12-equal-rates
Trong một quần thể, sinh và chết dễ xảy ra như nhau, và người quản lí nói: "Số lượng ổn định, nên không có gì nguy hiểm." Bạn trả lời thế nào với 5 con vật, và thế nào với 5 000 con?
:::

::: check chk:f5-12-two-islands
Bạn có thể đặt 10 con cái lên một hòn đảo, hoặc đặt 5 con lên mỗi đảo trong hai hòn đảo. Theo @eq:f5-12-extinction, kế hoạch nào có xác suất mất tất cả nhỏ hơn? Công thức bỏ qua loại không may nào, và điều đó thay đổi gì?
:::
