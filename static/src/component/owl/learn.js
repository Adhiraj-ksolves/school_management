/** @odoo-module **/

import { registry } from "@web/core/registry"
import {Component, useState} from "@odoo/owl";


export class myClass extends Component{

 static template = "school_management.learn_js";


    setup(){
        this.state = useState({value: 0})
    }

    increment(){
        this.state.value++;
    }

    decrement(){
        this.state.value--;
    }

}
registry.category("actions").add('school_management.learn_action', myClass)

