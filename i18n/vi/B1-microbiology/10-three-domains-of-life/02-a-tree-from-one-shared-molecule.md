---
title: Một cái cây từ một phân tử chung
source: content/B1-microbiology/10-three-domains-of-life/02-a-tree-from-one-shared-molecule.md
source_hash: "9a65b6fe"
translator: agent:b1-ch10
reviewed_by: ""
---

Mười hai sợi chữ cái nằm trong một tệp nhỏ. Mỗi sợi đến từ một thư viện trình tự công cộng. Bốn sợi thuộc về vi khuẩn: *Escherichia coli* trong ruột, trực khuẩn cỏ khô, *Streptomyces coelicolor* mọc thành sợi trong đất, và một *Synechocystis* sống nhờ ánh sáng. Bốn sợi thuộc về vi khuẩn cổ: cái que trong bùn, *Haloferax volcanii* từ Biển Chết, *Saccharolobus solfataricus* từ suối acid nóng, và *Promethearchaeum syntrophicum* từ bùn dưới đáy biển sâu. Bốn sợi thuộc về sinh vật nhân thực: một loài nấm men, cải Arabidopsis, tế bào hình chiếc dép *Paramecium caudatum* trong ao, và một con người.

Mở tệp ra, bạn thấy 19 260 chữ cái thuộc bốn loại. Làm sao đi từ đó đến một cái cây? Có hai cách. Cách thứ nhất cắt sợi ra, như nhóm của Woese đã làm, và về nguyên tắc không cần máy tính. Cách thứ hai xếp các chữ cái thẳng hàng.

## Đếm xem hai sợi chung nhau những gì

Cắt mỗi sợi sau mỗi chữ G, và giữ những mảnh từ sáu chữ trở lên. Bây giờ lấy hai sợi và tìm những mảnh bằng nhau. Hai sợi giống nhau đến đâu? Woese và Fox dùng một thước đo đơn giản. Đếm số chữ cái trong những mảnh mà cả hai cùng có, nhân đôi, rồi chia cho số chữ cái trong mọi mảnh được đếm của cả hai [@woese1977]:

$$ S_{AB} = \frac{2 N_{AB}}{N_A + N_B} . $$

Hai sợi bằng nhau có giá trị 1. Hai sợi không có mảnh chung nào có giá trị 0.

::: example ex:b1-10-count-two (Đếm hai cặp)
Trong tệp của chúng ta, *Escherichia coli* có các mảnh với tổng cộng 585 chữ cái, trực khuẩn cỏ khô 582, và cái que trong bùn 597.

*Escherichia coli* và trực khuẩn cỏ khô chung nhau 19 mảnh với 138 chữ cái:
$$ S_{AB} = \frac{2 \times 138}{585 + 582} = 0.237 . $$

*Escherichia coli* và cái que trong bùn chung nhau 9 mảnh với 59 chữ cái:
$$ S_{AB} = \frac{2 \times 59}{585 + 597} = 0.100 . $$

*0,1 có nhiều không?* Hãy xáo các chữ cái của cả hai sợi, như bạn xáo bài, rồi đếm lại. Chúng tôi làm việc này 100 lần cho mỗi cặp. Các sợi đã xáo chung nhau trung bình khoảng 0,02, và hiếm khi hơn 0,06. Vậy 0,1 lớn hơn mức ngẫu nhiên, mà vẫn chưa bằng một nửa của 0,237.
:::

Bây giờ làm thế cho mọi cặp. @fig:b1-10-shared-pieces cho thấy 66 kết quả đếm dưới dạng các ô đậm và nhạt. Ba khối đậm đứng trên đường chéo, và giữa chúng là những vùng nhạt. Đây lại là bức tranh của năm 1977.

::: figure fig:b1-10-shared-pieces {fig=b1-10-shared-pieces width=1 alt="Một bảng vuông mười hai hàng và mười hai cột gồm các ô xám, đậm hơn khi phần chung lớn hơn. Các hàng là E. coli, trực khuẩn cỏ khô, Streptomyces, Synechocystis, Methanothermobacter, Haloferax, Saccharolobus, Promethearchaeum, người, nấm men, cải Arabidopsis và Paramecium. Ba khối có khung, mỗi khối bốn nhân bốn ô trên đường chéo, là đậm: vi khuẩn với giá trị 0,22 đến 0,30, vi khuẩn cổ 0,12 đến 0,30, sinh vật nhân thực 0,25 đến 0,34. Mọi ô ngoài khung đều nhạt, từ 0,03 đến 0,10."}
Hai RNA ribosome chung nhau bao nhiêu? Mỗi ô là một cặp, và con số là $S_{AB}$ nhân 100. Đậm hơn nghĩa là nhiều hơn. Các khung cho thấy ba lãnh giới. Đếm từ bộ dữ liệu của chương này.
:::

Hãy nhìn những vùng nhạt. Vi khuẩn và vi khuẩn cổ chung nhau trung bình 0,08, vi khuẩn cổ và sinh vật nhân thực 0,07, vi khuẩn và sinh vật nhân thực 0,05. Ba con số nhỏ gần như nhau. Nếu vi khuẩn cổ là những vi khuẩn lạ, vùng thứ nhất phải đậm hơn hai vùng kia nhiều.

## Xếp các chữ cái thẳng hàng

Đếm mảnh thì lãng phí nhiều. Một chữ cái đổi ở giữa phá hỏng cả một mảnh. Cách tốt hơn là viết các sợi dưới nhau, sao cho những chữ cái ở cùng một chỗ trong ribosome đứng trong một cột. Chỗ nào một sợi đã mất hay thêm vài chữ, bạn để một khoảng trống. Máy tính tìm cách xếp có nhiều chữ bằng nhau và ít khoảng trống. @fig:b1-10-same-stretch cho thấy một phần ngắn.

::: figure fig:b1-10-same-stretch {fig=b1-10-same-stretch width=1 alt="Sáu hàng chữ cái dưới nhau: E. coli, trực khuẩn cỏ khô, sinh vật tạo methane trong bùn, Haloferax, nấm men và người. Một đoạn dài ở giữa, GUGCCAGC rồi A hoặc C rồi GCCGCGGUAA, gần như giống nhau ở cả sáu hàng và được tô nền ở chỗ cả sáu chữ trùng nhau. Ở bên trái, vi khuẩn có GCUAACU và các sinh vật khác có GGCAAG. Ở bên phải, các chữ khác nhau giữa ba nhóm."}
Cùng một chỗ trong sáu ribosome. Các cột tô nền có một chữ duy nhất ở cả sáu hàng. Dấu gạch là một khoảng trống. Các hàng của một lãnh giới trông giống nhau cả ở ngoài phần tô nền.
:::

Phần giữa được tô nền hầu như không khác nhau giữa một vi khuẩn và một con người. Ở đây ribosome đọc thông điệp, và một thay đổi sẽ gây hại cho tế bào. Trong cả tệp, 1 152 cột có chữ cái ở cả mười hai sợi, và 364 cột trong số đó, khoảng một phần ba, có cùng một chữ ở cả mười hai.

## Từ khác biệt đến khoảng cách

Giữa *Escherichia coli* và bạn, 542 trong 1 152 vị trí khác nhau, tức 47 phần trăm. Đó có phải là số thay đổi đã xảy ra không? Không, nó ít hơn. Một vị trí có thể đổi hai lần, và khi ấy bạn thấy một khác biệt hoặc không thấy gì. Hai sợi hoàn toàn ngẫu nhiên vẫn trùng nhau ở một phần tư số vị trí, vì chỉ có bốn chữ cái. Một công thức của Jukes và Cantor hiệu chỉnh điều này. Nó giả định rằng mỗi chữ cái đổi thành mỗi chữ khác với tần số như nhau:

$$ d = -\tfrac{3}{4} \ln\!\left(1 - \tfrac{4}{3} p\right), $$

trong đó $p$ là tỉ lệ các vị trí khác nhau và $d$ là số thay đổi ước tính cho mỗi vị trí.

::: example ex:b1-10-hidden-changes (Bao nhiêu thay đổi bị che khuất?)
*Họ hàng gần.* *Escherichia coli* và trực khuẩn cỏ khô khác nhau ở 210 trong 1 152 vị trí, nên $p = 210/1152 = 0.1823$. Khi đó
$$ d = -\frac{3}{4} \ln\left(1 - \frac{4}{3} \times 0.1823\right) = 0.209 . $$
Ít thay đổi bị che khuất: khoảng 0,03 cho mỗi vị trí.

*Họ hàng xa.* *Escherichia coli* và bạn: $p = 542/1152 = 0.4705$, và
$$ d = -\frac{3}{4} \ln\left(1 - \frac{4}{3} \times 0.4705\right) = 0.740 . $$
Hơn một phần ba số thay đổi không để lại khác biệt nào nhìn thấy được.
:::

Khi có khoảng cách cho mỗi cặp, máy tính có thể dựng một cái cây. Nó tìm hai ngọn là láng giềng của nhau, nối chúng lại, và lặp lại cho đến khi còn một cái cây. Phương pháp này tên là nối láng giềng (neighbour joining) [@saitou1987]. Độ dài các đường là số thay đổi ước tính.

::: tree tree:b1-10-twelve (Mười hai sinh vật và một phân tử) {data=twelve-rrna fig=fig:b1-10-tree-of-twelve}
Nguồn: mười hai trình tự RNA ribosome công cộng, được xếp thẳng hàng bằng chương trình của chúng tôi. Phương pháp: khoảng cách Jukes và Cantor trên 1 152 vị trí, và nối láng giềng. Độ ủng hộ của mỗi nhánh, từ 1 000 lần lặp, có trên hình. Phương pháp này không cho gốc cây. Gốc trong hình đến từ các cặp gene cổ [@iwabe1989; @gogarten1989].
:::

::: figure fig:b1-10-tree-of-twelve {fig=b1-10-tree-of-twelve width=1 alt="Một cái cây nằm ngang có mười hai ngọn trong ba nhóm. Vi khuẩn: Synechocystis, E. coli, trực khuẩn cỏ khô và Streptomyces. Vi khuẩn cổ: Methanothermobacter, Haloferax, Promethearchaeum và Saccharolobus. Sinh vật nhân thực: người, Paramecium, nấm men và cải Arabidopsis, trên một đường dài của riêng chúng. Nhánh của mỗi nhóm có độ ủng hộ 100. Bên trong các nhóm, độ ủng hộ là 93 và 43 ở vi khuẩn, 98 và 81 ở vi khuẩn cổ, 67 và 84 ở sinh vật nhân thực. Một đường đứt nét ở bên trái đánh dấu gốc cây. Một thanh cho thấy 0,1 thay đổi cho mỗi vị trí."}
Cái cây mà chương trình của chúng tôi vẽ ra từ một phân tử. Chiều dài của một đường từ trái sang phải đếm các thay đổi. Mỗi con số đứng cạnh một chỗ rẽ, và là độ ủng hộ, tính bằng phần trăm, của nhánh dẫn đến chỗ rẽ ấy. Gốc cây đứt nét không lấy từ các dữ liệu này.
:::

## Nhánh nào đáng tin?

Các con số ở nhánh là *độ ủng hộ*. Chương trình rút thăm 1 152 cột từ 1 152 cột, nên vài cột được rút hai lần và vài cột không được rút lần nào. Nó dựng lại cái cây, tổng cộng 1 000 lần. Độ ủng hộ 100 nghĩa là lần nào nhánh ấy cũng trở lại.

Mỗi lãnh giới trong ba lãnh giới có độ ủng hộ 100. Bên trong các lãnh giới thì khác. Trong cây của chúng ta, nấm men và cải Arabidopsis đứng cùng nhau với độ ủng hộ 84, còn bạn đứng ngoài. Điều này sai. Các so sánh trên nhiều protein đặt nấm men cạnh động vật, và thực vật ở ngoài [@baldauf1993]. Vậy độ ủng hộ 84 có thể nằm trên một nhánh sai. Một phân tử chứa quá ít để giải quyết mọi câu hỏi. Độ ủng hộ cho bạn biết *những dữ liệu này* nói chắc đến đâu, chứ không cho biết chúng có nói sự thật hay không.

## Giống nhau và có họ với nhau

Bây giờ đến tiên đoán thứ nhất của bạn. Hãy đếm số vị trí khác nhau cho ba tế bào. Hai cái que khác nhau ở 32 phần trăm số vị trí. Bạn và cái que trong bùn khác nhau ở 42 phần trăm, bạn và trực khuẩn cỏ khô ở 46 phần trăm. Vậy hai cái que *giống nhau* nhất.

Chúng có phải cũng là *họ hàng* gần nhất không? Đường dẫn đến sinh vật nhân thực dài: sợi này đã thay đổi nhiều trên đường đến bạn, và điều đó làm bạn không giống ai cả. Quan hệ họ hàng hỏi một điều khác: hai sinh vật nào có chung một tổ tiên muộn nhất? Muốn trả lời, bạn cần gốc cây, mà cây của một phân tử lấy từ các tế bào đang sống thì không có gốc. Năm 1989 hai nhóm tìm ra một lối đi. Vài gene đã được nhân đôi trước tổ tiên chung cuối cùng của mọi sự sống, nên mọi tế bào đều có cả hai bản. Khi đó cây của bản này có thể làm nhóm ngoài cho cây của bản kia. Với những cặp như thế, gốc cây rơi vào giữa vi khuẩn ở một bên và vi khuẩn cổ cùng sinh vật nhân thực ở bên kia [@iwabe1989; @gogarten1989]. Theo gốc ấy, cái que trong bùn có họ với bạn gần hơn với trực khuẩn cỏ khô. Tập E15 hỏi gốc cây này chắc đến đâu.

::: lab lab:b1-10-a-tree-of-twelve (Dựng tay một cây mười hai loài) {kind=data data=twelve-rrna hazard=0 minutes=75 replicates=3 people=none control="cũng phép đếm ấy với các chữ cái đã xáo, trong bảng chance.csv"}
*Câu hỏi.* Bạn có tìm ra ba lãnh giới từ một bảng các mảnh chung, không cần chương trình dựng cây không?

*Tiên đoán của bạn.* Hãy viết ra trong mười hai sinh vật, bạn chờ đợi hai sinh vật nào nối với nhau trước tiên, và lãnh giới nào bên trong pha trộn nhất.

*Cách làm.*

1. Mở `shared-pieces.csv`. Lấy sáu sinh vật này: *Escherichia coli*, trực khuẩn cỏ khô, cái que trong bùn (*Methanothermobacter*), *Haloferax*, người, nấm men. Viết 15 giá trị vào một bảng nhỏ.
2. Tìm giá trị lớn nhất. Nối hai sinh vật ấy trên giấy bằng một dấu ngoặc ở độ cao này.
3. Coi cặp đã nối là một. Giá trị của nó với mỗi sinh vật khác là trung bình của hai giá trị. Quay lại bước 2, cho đến khi cả sáu gắn với nhau.
4. *Đối chứng.* Mở `chance.csv`. Với mỗi cặp có giá trị trung bình sau 100 lần xáo, và giá trị mà 95 trong 100 lần nằm dưới. Những chỗ nối nào của bạn nằm trên giá trị ấy?
5. Làm lại các bước 1 đến 3 với hai cách chọn sáu sinh vật khác.
6. Bây giờ so sánh với cái cây trong @fig:b1-10-tree-of-twelve, và với tiên đoán của bạn.

*Điều bạn sẽ thấy.* Trong lần chọn thứ nhất, người và nấm men nối ở 0,33, hai vi khuẩn cổ ở 0,30, và hai vi khuẩn ở 0,24. Sau đó không có gì nữa cho đến khoảng 0,09, thấp hơn nhiều. Vậy ba nhóm thì chắc, còn thứ tự chúng nối với nhau thì không.

*Điều có thể sai.* Hai sợi có thể chung một mảnh ngắn do ngẫu nhiên. Và chính chúng tôi đã chọn mười hai sinh vật, nên một dạng sống vắng mặt ở đây không thể hiện ra.
:::

Tệp còn có hai sợi nữa. Những vật thể màu xanh trong tế bào cải Arabidopsis, tức lục lạp của nó, có ribosome riêng. Nếu lục lạp từng là một vi khuẩn tự do, do [[endosymbiosis|nội cộng sinh]], thì RNA của nó phải rơi vào đâu? Nó chung 0,33 với *Synechocystis*, sinh vật sống nhờ ánh sáng, và 0,06 với RNA từ nhân của *chính cây ấy*. Trong cây của cả mười bốn sợi, nó đứng cạnh *Synechocystis* với độ ủng hộ 100. Sợi từ ti thể của cây cũng rơi vào giữa các vi khuẩn. Một tế bào lá giữ chữ cái của ba dòng sự sống.

::: check chk:b1-10-share-or-differ
Hai sợi không chung nhau mảnh nào từ sáu chữ trở lên, nên $S_{AB} = 0$. Điều đó có nghĩa là chúng khác nhau ở mọi vị trí không?
:::

::: check chk:b1-10-support-of-84
Một người bạn đọc "độ ủng hộ 84" thành "nhánh này đúng với xác suất 84 phần trăm". Sai ở đâu, và nhánh nào trong cây của chúng ta cho thấy điều đó?
:::
