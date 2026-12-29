---
title: Ba cách chép một chuỗi xoắn
source: content/G2-molecular-biology/03-copying-dna/01-three-ways-to-copy-a-helix.md
source_hash: "941974b1"
translator: agent:g2-ch03
reviewed_by: ""
---

Buổi tối, một tế bào *E. coli* rơi vào một chai nước dùng ấm. Cứ nửa giờ nó phân chia một lần. Sau mười giờ, tức là sau 20 vòng, có $2^{20} = 1048576$ tế bào, và nước dùng bắt đầu đục. Hãy lấy hai tế bào bất kì trong triệu tế bào ấy và so DNA của chúng. Từng chữ một đều giống nhau, trừ một chỗ chép sai hiếm hoi. Không tế bào nào có một bản danh sách để chép theo, ngoài DNA của chính nó. Vậy DNA phải chứa những gì cần để làm ra thêm DNA.

## Mỗi mạch là một cái khuôn

Từ Chương 2, Chuỗi xoắn kép, bạn biết A đứng đối diện T và G đối diện C. Vậy nếu biết một mạch, bạn biết mạch kia. Hãy lấy tay che dòng dưới và tự viết nó ra:

| | |
| --- | --- |
| mạch 1 | 5'-A T G G T G C A T-3' |
| mạch 2 | 3'-T A C C A C G T A-5' |

Một cái khuôn làm việc như thế. Cái khuôn và cái bánh lấy ra từ khuôn không giống nhau, nhưng cái này định hình cái kia. James Watson và Francis Crick đã nói vậy vào mùa xuân năm 1953, trong bài báo thứ hai của hai người về DNA [@watsoncrick1953b]. Họ viết: hãy để hai mạch rời nhau, và để mỗi mạch gom các bạn ghép mới dọc theo chiều dài của nó.

Một mạch được đọc để làm ra mạch bạn của nó gọi là *mạch khuôn*. Mạch khuôn không bị dùng hết. Chép xong nó vẫn ở đó, với đủ mọi chữ.

## Không phải ai cũng tin

Ý tưởng ấy hay, và có một lời phản đối nghiêm túc. Hai mạch không nằm cạnh nhau như hai thanh ray của đường tàu. Chúng quấn quanh nhau, cứ khoảng 10,5 cặp một vòng. Muốn kéo chúng rời ra, bạn phải tháo từng vòng xoắn.

::: example ex:g2-03-turns (Bao nhiêu vòng xoắn?)
Vòng DNA của *E. coli* K-12 có 4 639 221 cặp [@blattner1997]. Hai mạch quấn quanh nhau
$$ \frac{4639221}{10.5} = 442000 $$
lần. Tất cả các vòng xoắn ấy phải biến mất khi hai vòng DNA rời nhau.

Bốn mươi phút là 2 400 giây, nên trung bình mỗi giây có $442000/2400 = 184$ vòng được tháo. Hai chỗ chia nhau công việc, như bạn sẽ thấy ở @sec:where-copying-begins, và ở mỗi chỗ DNA xoay khoảng 92 vòng trong một giây. Thế là nhanh hơn bánh của một chiếc xe đua.
:::

Năm 1954 Max Delbrück thấy điều này khó tin [@delbruck1954]. Delbrück đề nghị một cách khác. Cứ vài vòng xoắn lại cắt các mạch, nối phần mới với phần cũ qua chỗ cắt, và không cần tháo xoắn trên một quãng dài nào cả. Sau một lần chép như thế, mỗi mạch là một tấm vá gồm cũ và mới.

Còn một cách thứ ba. Có lẽ chuỗi xoắn cũ vẫn nguyên vẹn và chỉ làm mẫu, như một bức tượng làm mẫu cho hoạ sĩ. Khi ấy cả hai mạch của chuỗi xoắn mới đều mới.

## Ba mô hình đặt cạnh nhau

Hãy gọi tên ba cách ấy. Các tên nói vật liệu *cũ* đi về đâu.

::: definition def:g2-03-semiconservative (Tái bản bán bảo toàn) {lean="none: a statement about which molecules hold old material, tested by experiment"}
Trong **tái bản bán bảo toàn**, hai mạch của một chuỗi xoắn DNA rời nhau, và mỗi mạch nhận một mạch bạn mới. Vậy mỗi chuỗi xoắn con có một mạch cũ và một mạch mới.
:::

Cái tên có nghĩa là "giữ lại một nửa". Trong mô hình *bảo toàn*, chuỗi xoắn cũ được giữ nguyên với cả hai mạch. Trong mô hình *phân tán*, vật liệu cũ nằm rải rác thành từng quãng ngắn trên mọi mạch. @fig:g2-03-three-models theo dõi mỗi mô hình qua hai vòng.

::: figure fig:g2-03-three-models {fig=g2-03-three-models width=1 alt="Ba hàng, mỗi hàng một mô hình. Mỗi hàng cho thấy một chuỗi xoắn kép cũ, hai chuỗi sau một lần chép, bốn chuỗi sau hai lần chép, và các băng tiên đoán trên một thang từ nhẹ đến nặng. Bán bảo toàn: các chuỗi nửa cũ và một băng ở giữa, rồi hai chuỗi nửa cũ và hai chuỗi mới với một băng giữa và một băng nhẹ. Bảo toàn: chuỗi cũ nguyên vẹn, với một băng nặng và một băng nhẹ cả hai lần. Phân tán: mọi mạch là một hỗn hợp, với một băng ở giữa rồi một băng nằm giữa băng giữa và băng nhẹ."}
Ba mô hình qua hai vòng sao chép. Mạch cũ màu xanh, mạch mới màu đỏ. Bên phải là các băng mà mỗi mô hình tiên đoán khi DNA được phân loại theo khối lượng riêng, sau một và sau hai vòng.
:::

Bây giờ giả sử bạn phân loại được DNA theo nặng nhẹ, DNA cũ thì nặng và DNA mới thì nhẹ. Khi ấy các mô hình nói khác nhau, và bạn chỉ ra được khác ở đâu.

::: compare cmp:g2-03-predictions (Các mô hình tiên đoán gì)
| | Bán bảo toàn | Bảo toàn | Phân tán |
| --- | --- | --- | --- |
| Sau một vòng | mọi DNA nặng một nửa | một nửa nặng, một nửa nhẹ | mọi DNA nặng một nửa |
| Sau hai vòng | một nửa là loại nặng một nửa, một nửa nhẹ | một phần tư nặng, ba phần tư nhẹ | mọi DNA nặng một phần tư |
| Sau nhiều vòng | hai phân tử vẫn nặng một nửa | một phân tử vẫn nặng | mọi DNA gần như nhẹ |
| Nếu tách hai mạch sau một vòng | một mạch nặng, một mạch nhẹ | hai mạch của một chuỗi giống nhau | mọi mạch nặng một nửa |
:::

Sau một vòng, mô hình thứ nhất và thứ ba nói cùng một điều. Vậy một vòng chưa đủ. Bạn cần vòng thứ hai, hoặc phải tách hai mạch. Một thí nghiệm tốt đo ở chỗ các đối thủ nói khác nhau.

## Đếm các mạch cũ

Mô hình thứ nhất khẳng định một điều chính xác về các con số. Bạn chứng minh được nó mà không cần ống nghiệm.

::: proposition prop:g2-03-two-old-strands (Hai phân tử giữ hai mạch cũ)
Bắt đầu với một chuỗi xoắn kép và chép nó $n$ vòng theo cách bán bảo toàn, với $n \ge 1$. Không phân tử nào bị mất, và mỗi mạch được chép một lần trong mỗi vòng. Khi ấy có $2^n$ phân tử, và đúng hai phân tử trong số đó chứa một mạch của chuỗi xoắn đầu tiên.
:::

::: proof
*Số phân tử.* Trong một vòng, mỗi phân tử cho hai. Một phân tử thành $2$, rồi $4$, và sau $n$ vòng thành $2^n$.

*Các mạch cũ.* Chuỗi xoắn đầu tiên có hai mạch. Việc chép không cắt mạch nào và không nối mạch nào vào mạch khác, nên sau số vòng bất kì vẫn có hai mạch cũ, không hơn không kém. Mọi mạch khác được làm ra sau và là mạch mới.

*Chúng nằm trong hai phân tử khác nhau.* Trong vòng đầu, hai mạch cũ rời nhau, và mỗi mạch nhận một mạch bạn mới. Vậy sau vòng 1 không phân tử nào giữ cả hai. Trong mỗi vòng sau, một mạch cũ rời mạch bạn của nó và nhận một mạch bạn vừa được làm ra. Vậy hai mạch cũ không bao giờ gặp lại nhau, và đúng hai phân tử chứa một mạch cũ.
:::

Chứng minh này đếm các mạch, và một chương trình máy tính chuyên về chứng minh kiểm tra được nó. Nó không nói gì về hoá học. Nó nói điều gì sẽ xảy ra *nếu* tế bào chép theo cách này. Tế bào có làm thế hay không là câu hỏi cho một thí nghiệm, không phải cho một chứng minh.

::: example ex:g2-03-ten-rounds (Sau mười vòng)
Sau 10 vòng có $2^{10} = 1024$ phân tử. Hai phân tử chứa một mạch cũ. Phần của chúng là $2/1024 = 0.00195$, khoảng 2 trên 1 000.

1 022 phân tử kia có cả hai mạch đều mới. Còn các *chữ* thì sao? Chúng giống nhau trong cả 1 024 phân tử. Vật liệu cũ loãng dần từ vòng này sang vòng khác, còn thông tin thì không.
:::

::: check chk:g2-03-four-rounds
Một chuỗi xoắn được chép bốn lần theo cách bán bảo toàn. Có bao nhiêu phân tử, bao nhiêu phân tử chứa một mạch cũ, và bao nhiêu mạch đơn là mới?
:::

::: check chk:g2-03-conservative-count
Hãy đếm như thế cho mô hình bảo toàn: sau bốn vòng, bao nhiêu phân tử chứa vật liệu cũ, và mỗi phân tử ấy chứa bao nhiêu mạch cũ?
:::
