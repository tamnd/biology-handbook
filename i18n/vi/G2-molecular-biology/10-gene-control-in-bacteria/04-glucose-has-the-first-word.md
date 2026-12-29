---
title: Glucose lên tiếng trước
source: content/G2-molecular-biology/10-gene-control-in-bacteria/04-glucose-has-the-first-word.md
source_hash: "e27114b9"
translator: agent:g2-ch10
reviewed_by: ""
---

Hãy trở lại bình đầu tiên. Trong những giờ đầu, glucose và lactose cùng có mặt. Lactose nhả protein ức chế ra, nên các gene dùng lactose đáng lẽ phải mở. Vậy mà chúng gần như đóng. Thế thì glucose cũng có tiếng nói, và ở *E. coli* nó lên tiếng trước.

::: definition def:g2-10-catabolite-repression (Ức chế dị hoá) {lean="none: a term of physiology"}
**Ức chế dị hoá** là tình trạng các gene dùng những thức ăn khác được đọc rất ít chừng nào tế bào còn lấy vào một thức ăn giúp nó lớn tốt hơn, chẳng hạn glucose.
:::

Cái tên có trước lời giải thích. Người ta từng nghĩ rằng một chất dị hoá, tức một mảnh của thức ăn đã bị phân giải, đóng vai chất ức chế. Sự việc không diễn ra như thế. Có hai việc khác xảy ra, và sách giáo khoa thường chỉ kể việc thứ nhất.

## Một tin báo đói

Năm 1965, Richard Makman và Earl Sutherland tìm thấy trong *E. coli* một phân tử nhỏ đã được biết ở động vật, AMP vòng. Khi tế bào dùng glucose, có ít chất này. Khi glucose cạn, có nhiều hơn [@makman1965]. Vậy AMP vòng có thể làm dấu hiệu báo đói.

Một dấu hiệu cần có người đọc. Người đọc là một protein gồm hai chuỗi giống nhau, mỗi chuỗi 210 amino acid. Nó có hai tên, CAP và CRP. Ta nói CAP, còn nhiều bài báo nói CRP. Khi AMP vòng nằm trong nó, nó gắn vào một đoạn DNA cạnh promoter *lac*. Năm 1970, Geoffrey Zubay và cộng sự chứng minh trong một hỗn hợp không có tế bào sống rằng CAP và AMP vòng *tăng* việc làm ra LacZ [@zubay1970].

Đây là điều khiển bằng cách *khởi động*, ngược với protein ức chế. Tự nó, promoter *lac* yếu, và polymerase ít khi ở lại trên đó. CAP chạm vào polymerase và giúp giữ nó tại chỗ. Nó cũng uốn DNA khoảng 90 độ, như một tinh thể cho thấy [@schultz1991].

Vậy hai protein canh giữ một promoter. Một cái nói "có lactose", và cái kia nói "không có glucose". Mỗi lá phiếu đáng giá bao nhiêu? Thomas Kuhlman và cộng sự lấy một chủng không làm ra cũng không phá huỷ được AMP vòng, và không có LacY. Nhờ thế họ đặt được cả hai tín hiệu bằng tay. Họ đo LacZ trong các tế bào đang lớn [@kuhlman2007].

| | Không có IPTG | Có IPTG |
| --- | --- | --- |
| Không có AMP vòng | 0,02 | 4,8 |
| Có AMP vòng | 0,7 | 1 100 |

Các con số là hoạt tính của LacZ theo một đơn vị của phòng thí nghiệm. Ở hàng đầu, các gene coi như im lặng, dù chất cảm ứng có làm gì.

::: example ex:g2-10-two-votes (Mỗi lá phiếu đáng giá bao nhiêu?)
*Chất cảm ứng.* Không có AMP vòng, nó đem lại hệ số $4.8/0.02 = 240$. Có AMP vòng, nó đem lại $1100/0.7 = 1571$.

*AMP vòng.* Không có IPTG, nó đem lại $0.7/0.02 = 35$. Có IPTG, nó đem lại $1100/4.8 = 229$.

*Cả hai.* Từ ô thấp nhất tới ô cao nhất, hệ số là $1100/0.02 = 55000$. Nếu hai lá phiếu không giúp nhau, bạn sẽ chờ đợi $240 \times 35 = 8400$. Hệ số đo được lớn hơn sáu lần thế, vậy hai tín hiệu giúp nhau.
:::

## Cánh cửa đóng

Trong nhiều năm, câu chuyện về cái đói này được coi là toàn bộ lí do khiến glucose đi trước. Có thể kiểm tra nó. Nếu lí do là ít AMP vòng, thì tế bào trên glucose phải có ít chất ấy hơn tế bào trên lactose. Và tế bào nhận AMP vòng từ bên ngoài phải mở các gene dùng lactose dù có glucose.

::: evidence ev:g2-10-is-it-cyclic-amp (Có phải AMP vòng giữ các gene đóng không?)
*Câu hỏi.* Glucose đóng các gene *lac* bằng cách hạ AMP vòng và CAP, hay bằng cách giữ chất cảm ứng ở ngoài?

*Phương pháp.* Toshifumi Inada, Keiko Kimata và Hiroji Aiba nuôi *E. coli* trên glucose và lactose. Họ đo AMP vòng, CAP và RNA thông tin *lac* trong cả hai pha sinh trưởng [@inada1996].

*Đối chứng.* Họ dùng tế bào có một CAP hoạt động không cần AMP vòng, để ít AMP vòng không tắt được nó. Và họ dùng tế bào không có protein ức chế, hoặc có IPTG, chất không cần cánh cửa của lactose.

*Kết quả.* Trong pha lactose, AMP vòng và CAP không cao hơn trong pha glucose. AMP vòng tăng trong một lúc ngắn, ở quãng ngừng giữa hai pha. Glucose vẫn ghìm các gene ở tế bào có CAP không cần AMP vòng. Nó mất tác dụng khi không còn protein ức chế hoặc khi có IPTG.

*Loại trừ.* Rằng ít AMP vòng là lí do chính khiến các gene đóng khi có glucose.

*Còn bỏ ngỏ.* Khi các tác giả thêm AMP vòng, quãng ngừng biến mất. Vậy AMP vòng có góp phần vào lúc chuyển đổi. Và các chủng và thức ăn khác nhau, nên ở nơi khác phần đóng góp có thể khác.
:::

Vậy cái gì làm việc ấy? Là cánh cửa. *E. coli* lấy glucose vào qua một đội protein chạy tiếp sức, chúng treo một nhóm phosphate lên đường khi đường đi qua. Một thành viên của đội có tên ngắn là IIA. Khi glucose tràn vào, IIA trao phosphate đi và đứng đó tay không. IIA tay không gắn vào LacY từ phía trong và chặn nó lại. Thế là lactose ở ngoài, không có allolactose nào được làm ra, và protein ức chế ở yên chỗ cũ [@kimata1997; @gorke2008]. Điều này gọi là *loại trừ chất cảm ứng*, và @fig:g2-10-glucose-effect cho thấy nó.

Một năm sau, Kimata và cộng sự kiểm tra chính cánh cửa. Họ bỏ IIA đi, hoặc cho tế bào nhiều LacY hơn hẳn mức IIA chặn được. Cả hai lần, glucose mất phần lớn tác dụng lên các gene *lac* [@kimata1997]. IIA cũng buộc hai câu chuyện lại với nhau. Khi *có* phosphate, như lúc glucose đã hết, nó giúp bật enzyme làm ra AMP vòng [@gorke2008].

::: figure fig:g2-10-glucose-effect {fig=g2-10-glucose-effect width=1 alt="Hai tế bào cạnh nhau. Bên trái, có glucose: glucose đi vào qua cổng riêng của nó, protein IIA không có phosphate và bịt cổng của lactose, lactose ở ngoài, và protein ức chế ngồi trên DNA với một mũi tên đứt nét. Bên phải, không có glucose: IIA mang một phosphate, cổng mở, lactose đi vào, protein ức chế đã rời ra, CAP cùng AMP vòng ngồi cạnh promoter, và một mũi tên liền dẫn vào các gene."}
Vì sao glucose đi trước. Bên trái, IIA tay không chặn protein mang của lactose, nên không có chất cảm ứng nào được làm ra. Bên phải, IIA mang phosphate P, protein mang hoạt động, và CAP cùng AMP vòng giúp polymerase. Đây là hình vẽ.
:::

Hãy nhớ thứ tự. Trong một bình có cả hai loại đường, glucose giữ các gene *lac* đóng chủ yếu bằng cách giữ chất cảm ứng ở ngoài. CAP quyết định các gene được đọc mạnh đến đâu một khi protein ức chế đã rời ra, và nhiều gene khác dùng thức ăn cũng nghe theo nó.

::: simulation sim:g2-10-lac (Tế bào nào làm ra LacZ?) {sim=lac}
Chương trình `lac` chứa các quy tắc của chương này, và không chứa bảng đáp án nào. Nó hỏi trong tế bào có chất cảm ứng không, có protein ức chế nào giữ operator không, và CAP có giúp không. Rồi nó in *off* (tắt), *low* (thấp) hoặc *high* (cao) cho 14 kiểu gene trong 6 bình, và ghi chúng vào `sims/G2/lac/out/`. Tám hàng đầu là các dòng 1 đến 8 của @sec:two-copies-tell-what-can-travel. Tế bào lành ở mức *high* trên lactose và *off* trên glucose cùng lactose. Chương trình cũng đi qua mọi thể lưỡng bội từng phần mà các chữ của nó viết được. Trong 512 tế bào, một gene của protein ức chế hỏng và một gene lành, và cả 512 đều như khi có hai gene lành. Trong 540 tế bào, một operator đã đổi nằm cạnh một *lacZ* hoạt động, và cả 540 đều ở mức *high* mỗi khi không có glucose.

*Điều nó bỏ qua.* Ba mức là những chữ, không phải những lượng. Một gene thật đang *off* vẫn rò rỉ chút ít, và không có sự rò rỉ ấy thì không lactose nào khởi động được nó. Chương trình không biết thời gian, nên nó không có quãng ngừng giữa hai loại đường. Và ở đây glucose có hai tác dụng, như trong nhiều sách giáo khoa. Trong các tế bào của Inada và cộng sự, glucose mất tác dụng khi không còn protein ức chế [@inada1996].

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./G2/lac -genes "I- O+ Z+ / I+ O+ Z-"`. Với mỗi bình, bạn thấy cái gì có mặt và cái gì được đọc trên mỗi DNA. Sau đó hãy chạy với `-glucose door`, khi glucose chỉ giữ lactose ở ngoài, và với `-glucose cap`, khi nó chỉ lấy đi sự giúp đỡ của CAP. Hãy so sánh các dòng 1 và 2 trên glucose cùng lactose. Lần chạy nào trong hai lần khớp với @ev:g2-10-is-it-cyclic-amp?
:::

::: check chk:g2-10-broken-repressor-on-glucose
Một thể đột biến không có protein ức chế lớn lên trên glucose và lactose cùng lúc. Nó có làm ra LacZ trong pha thứ nhất không? Nó có còn một quãng ngừng dài không?
:::
